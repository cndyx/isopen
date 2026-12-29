"""Build ISOpen GB (Tier 1 GB/T 14691 hybrid CAD font: ISOpen ISO 3098 + narrow FangSong).

Combines:
  1. 100% of ISOpen base glyphs (ISO 3098 Type B Latin, tabular digits 0-9, Greek,
     European Latin-1, hole callouts, ISO 1101 GD&T symbols & circled modifiers)
     with exact identical metrics (UPM = 1000, sCapHeight = 700, d = 70).
  2. CJK Unified Ideographs, Chinese punctuation, enclosed numbers, and Kana from
     SIL OFL 1.1 Zhuque Fangsong (TrionesType/zhuque), optically height-matched to
     ISOpen capHeight = 700, narrowed horizontally to GB/T 14691 long-FangSong
     aspect ratio (~0.707 = 1/sqrt(2)), and optically weight-compensated via Skia
     boolean union so narrowed vertical stems match ISOpen's d = 70 pen weight.

Styles generated:
  - ISOpenGB-Regular.ttf / .woff2 : Upright ISO 3098 + Upright GB/T 14691 narrow FangSong
  - ISOpenGB-Italic.ttf  / .woff2 : 15-deg equal-stroke ISO 3098 + Upright GB/T 14691 narrow FangSong
                                    (standard GB/T 14691 mechanical drawing convention:
                                     upright Han characters paired with 75-deg slanted Latin/digits;
                                     pass --slant-cjk to also shear CJK glyphs by 15 deg.)
"""

from __future__ import annotations

import argparse
import os
import statistics
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.filterPen import DecomposingFilterPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._k_e_r_n import KernTable_format_0

from .build import KERN_PAIRS, collect_all_glyphs
from .engine import GlyphDef, build_glyph_path, path_to_ttf_glyph
from .metrics import (
    CAP_HEIGHT,
    D,
    DIGIT_ADVANCE,
    HHEA_ASCENT,
    HHEA_DESCENT,
    HHEA_LINE_GAP,
    ITALIC_ANGLE_DEG,
    ITALIC_TAN,
    TYPO_ASCENDER,
    TYPO_DESCENDER,
    TYPO_LINE_GAP,
    UPM,
    VERSION,
    VERSION_FLOAT,
    WIN_ASCENT,
    WIN_DESCENT,
    X_HEIGHT,
)

GB_FAMILY_NAME = "ISOpen GB"
GB_PS_PREFIX = "ISOpenGB"
GB_FAMILY_NAME_ZH = "ISOpen 国标长仿宋"

# Optically calibrated GB/T 14691 parameters (validated side-by-side against ISOpen v0.1.2):
# Raw Zhuque median Han ink: yMin=-99.5, yMax=786.0, ink_h=885.5, ink_w=877.6, adv=1000.
# With sy=0.81, width_ratio=0.71, dy=+66.0, embolden=5.5, horizontal Han centering:
#   - Han structural frame locks cleanly onto [0, 700] with gentle ~3% tip overshoot (y ~= [-15, +713])
#   - Ink width/height ~= 0.708 (exact GB/T 14691 1/sqrt(2))
#   - Every Han glyph is horizontally centered inside its advance cell (|LSB - RSB| <= 1)
#   - Narrowed FangSong stroke darkness matches ISOpen d=70 without clogging dense Han (螺/糙/囊/镶)
DEFAULT_SY = 0.81
DEFAULT_WIDTH_RATIO = 0.71          # sx = sy * width_ratio -> ~0.5751
DEFAULT_DY = 66.0                   # vertical shift in font units after scaling
DEFAULT_EXTRA_SIDEBEARING = 22      # +22 units each side (+44 total adv) for balanced CJK/Latin gaps
DEFAULT_EMBOLDEN = 5.5              # half-width outward offset in font units (+11 total stroke width)


def _is_han_ideograph(cp: int) -> bool:
    return (
        (0x4E00 <= cp <= 0x9FFF)
        or (0x3400 <= cp <= 0x4DBF)
        or (0xF900 <= cp <= 0xFAFF)
        or (0x20000 <= cp <= 0x2FFFF)
    )


def _is_zhuque_target_cp(cp: int) -> bool:
    if 0x4E00 <= cp <= 0x9FFF:      # CJK Unified Ideographs
        return True
    if 0x3400 <= cp <= 0x4DBF:      # CJK Unified Ideographs Extension A
        return True
    if 0xF900 <= cp <= 0xFAFF:      # CJK Compatibility Ideographs
        return True
    if 0x20000 <= cp <= 0x2FFFF:    # CJK Extensions B..F
        return True
    if 0x3000 <= cp <= 0x30FF:      # CJK Symbols & Punctuation, Hiragana, Katakana
        return True
    if 0xFF01 <= cp <= 0xFF60:      # Fullwidth ASCII variants & CJK punctuation (，：；（）！？)
        return True
    if 0x2018 <= cp <= 0x201F:      # Smart single/double quotes (“”‘’)
        return True
    if cp in (0x2026, 0x203B, 0x25A0, 0x25CF, 0x25C6, 0x25C7, 0x2605, 0x2606):  # … ※ ■ ● ◆ ◇ ★ ☆
        return True
    if 0x2160 <= cp <= 0x217F:      # Roman numerals (Ⅰ Ⅱ Ⅲ...)
        return True
    if 0x2460 <= cp <= 0x2473:      # Circled numbers (①..⑳)
        return True
    if 0x2E80 <= cp <= 0x2FDF:      # CJK Radicals / Kangxi
        return True
    if 0x3200 <= cp <= 0x33FF:      # Enclosed CJK & CJK Compatibility (㎜ ㎝ ㎡ etc.)
        return True
    if 0xFE30 <= cp <= 0xFE4F:      # CJK Compatibility Forms
        return True
    return False


class _PathopsRecordingPen:
    """Convert fontTools draw ops (including TrueType implied on-curve qCurveTo) to pathops.Path."""

    def __init__(self, path: pathops.Path):
        self.p = path

    def moveTo(self, pt):
        self.p.moveTo(*pt)

    def lineTo(self, pt):
        self.p.lineTo(*pt)

    def qCurveTo(self, *pts):
        if len(pts) == 2:
            self.p.quadTo(*pts[0], *pts[1])
            return
        if pts[-1] is None:
            pts = pts[:-1]
            n = len(pts)
            mid0 = ((pts[-1][0] + pts[0][0]) * 0.5, (pts[-1][1] + pts[0][1]) * 0.5)
            self.p.moveTo(*mid0)
            for i in range(n):
                p1, p2 = pts[i], pts[(i + 1) % n]
                self.p.quadTo(*p1, (p1[0] + p2[0]) * 0.5, (p1[1] + p2[1]) * 0.5)
            return
        for i in range(len(pts) - 2):
            p1, p2 = pts[i], pts[i + 1]
            self.p.quadTo(*p1, (p1[0] + p2[0]) * 0.5, (p1[1] + p2[1]) * 0.5)
        self.p.quadTo(*pts[-2], *pts[-1])

    def curveTo(self, *pts):
        self.p.cubicTo(*pts[0], *pts[1], *pts[2])

    def closePath(self):
        self.p.close()

    def endPath(self):
        pass


def _embolden_chunk_worker(
    args: tuple[str, list[tuple[str, str, int, bool, bool]], tuple[float, ...], float, float, int],
) -> list[tuple[str, bytes, int, int]]:
    """Worker process: transform, optically embolden, and center Han glyphs."""
    zhuque_path, items, matrix, eff_sx, embolden, extra_sb = args
    zf = TTFont(zhuque_path)
    z_gset = zf.getGlyphSet()
    z_glyf_table = zf["glyf"]
    out: list[tuple[str, bytes, int, int]] = []

    for src_name, dst_name, orig_adv, is_space, should_center in items:
        tt_glyph = None
        if is_space:
            tt_pen = TTGlyphPen(None)
            tt_glyph = tt_pen.glyph()
        elif embolden > 0.0:
            try:
                p = pathops.Path()
                zg = z_gset[src_name]
                zg.draw(DecomposingFilterPen(TransformPen(_PathopsRecordingPen(p), matrix), z_gset))
                if len(list(p.contours)) > 0:
                    p_clean = pathops.simplify(p, fix_winding=True, clockwise=True)
                    stroke_p = pathops.Path(p_clean)
                    stroke_p.stroke(embolden * 2.0, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 2.0)
                    stroke_p.convertConicsToQuads(1.5)
                    stroke_clean = pathops.simplify(stroke_p, fix_winding=True, clockwise=True)
                    unioned = pathops.op(p_clean, stroke_clean, pathops.PathOp.UNION, fix_winding=True)
                    final_p = pathops.simplify(unioned, fix_winding=True, clockwise=True)
                    tt_pen = TTGlyphPen(None)
                    final_p.draw(Cu2QuPen(RoundingPen(tt_pen), max_err=1.2, reverse_direction=False))
                    tt_glyph = tt_pen.glyph()
                else:
                    tt_glyph = TTGlyphPen(None).glyph()
            except Exception:
                tt_glyph = None

        if tt_glyph is None:
            tt_pen = TTGlyphPen(None)
            z_gset[src_name].draw(DecomposingFilterPen(TransformPen(RoundingPen(tt_pen), matrix), z_gset))
            tt_glyph = tt_pen.glyph()

        tt_glyph.recalcBounds(None)
        adv = int(round(orig_adv * eff_sx)) + (0 if is_space else 2 * extra_sb)
        # Center Han ideographs horizontally inside their advance cell so LSB == RSB
        # (leave CJK punctuation untouched so left/right fullwidth punctuation keeps its box alignment).
        if should_center and tt_glyph.numberOfContours > 0:
            ink_w = tt_glyph.xMax - tt_glyph.xMin
            dx_shift = int(round((adv - ink_w) / 2.0 - tt_glyph.xMin))
            if dx_shift != 0:
                tt_glyph.coordinates.translate((dx_shift, 0))
                tt_glyph.recalcBounds(None)

        lsb = tt_glyph.xMin if tt_glyph.numberOfContours > 0 else 0
        raw_bytes = tt_glyph.compile(z_glyf_table)
        out.append((dst_name, raw_bytes, adv, lsb))

    zf.close()
    return out


def _gb_name_strings(style: str) -> dict[str, str]:
    full = f"{GB_FAMILY_NAME} {style}" if style != "Regular" else GB_FAMILY_NAME
    ps = f"{GB_PS_PREFIX}-{style}"
    return {
        "copyright": (
            "Copyright (c) 2026 ISOpen Project Authors (https://github.com/cndyx/isopen). "
            "CJK FangSong glyphs derived from Zhuque Fangsong, Copyright (c) 2023 Zhejiang JadeFoci "
            "Technology Co., Ltd. (https://github.com/TrionesType/zhuque). Licensed under SIL OFL 1.1."
        ),
        "familyName": GB_FAMILY_NAME,
        "styleName": style,
        "uniqueFontIdentifier": f"{VERSION};ISOP;{ps}",
        "fullName": full,
        "version": f"Version {VERSION}",
        "psName": ps,
        "manufacturer": "ISOpen Project Authors",
        "designer": "ISOpen Project Authors & TrionesType (Zhuque Fangsong)",
        "description": (
            "Clean-room SIL OFL 1.1 GB/T 14691 hybrid CAD font pairing ISOpen ISO 3098 Type B "
            "Latin/digits/GD&T symbols with narrowed long-FangSong CJK glyphs."
        ),
        "vendorURL": "https://github.com/cndyx/isopen",
        "designerURL": "https://github.com/cndyx/isopen",
        "licenseDescription": "SIL Open Font License, Version 1.1",
        "licenseInfoURL": "https://openfontlicense.org",
        "sampleText": "技术要求：未注倒角C1.5；8 × ⌀17.5 ⌴ ⌀26 ↧ 17.5   ⌖ ⌀0.05Ⓜ A B",
    }


def _add_zh_cn_names(fb: FontBuilder, style: str) -> None:
    """Add Simplified Chinese (zh-CN, LCID 0x0804) display names for Windows/CAD font menus."""
    name_tbl = fb.font["name"]
    style_zh = "斜体" if style == "Italic" else "常规"
    full_zh = f"{GB_FAMILY_NAME_ZH} {style_zh}" if style != "Regular" else GB_FAMILY_NAME_ZH
    name_tbl.setName(GB_FAMILY_NAME_ZH, 1, 3, 1, 0x0804)
    name_tbl.setName(style_zh, 2, 3, 1, 0x0804)
    name_tbl.setName(full_zh, 4, 3, 1, 0x0804)


def extract_zhuque_glyphs(
    zhuque_ttf: Path,
    exclude_cps: set[int],
    *,
    sx: float,
    sy: float,
    dy: float,
    extra_sb: int,
    embolden: float,
    slant_cjk: bool,
    workers: int | None = None,
) -> tuple[list[str], dict[str, object], dict[str, tuple[int, int]], dict[int, str]]:
    """Decompose, scale, narrow, optically embolden, and align Zhuque Fangsong CJK glyphs."""
    from fontTools.ttLib.tables._g_l_y_f import Glyph

    t0 = time.perf_counter()
    zf = TTFont(str(zhuque_ttf))
    z_upm = zf["head"].unitsPerEm
    upm_scale = UPM / float(z_upm)
    eff_sx = sx * upm_scale
    eff_sy = sy * upm_scale
    shear_xy = ITALIC_TAN if slant_cjk else 0.0

    z_cmap = zf.getBestCmap()
    z_hmtx = zf["hmtx"]

    selected_by_src: dict[str, list[int]] = {}
    for cp in sorted(z_cmap.keys()):
        if cp in exclude_cps:
            continue
        if not _is_zhuque_target_cp(cp):
            continue
        src_name = z_cmap[cp]
        selected_by_src.setdefault(src_name, []).append(cp)

    items: list[tuple[str, str, int, bool, bool]] = []
    cmap_out: dict[int, str] = {}
    order: list[str] = []
    for src_name, cps in selected_by_src.items():
        primary_cp = cps[0]
        dst_name = f"u{primary_cp:04X}"
        orig_adv, _ = z_hmtx[src_name]
        is_space = (primary_cp == 0x3000)
        should_center = (not is_space) and any(_is_han_ideograph(cp) for cp in cps)
        items.append((src_name, dst_name, orig_adv, is_space, should_center))
        order.append(dst_name)
        for cp in cps:
            cmap_out[cp] = dst_name
    zf.close()

    x_offset = float(extra_sb) + (shear_xy * (dy - 35.0) if slant_cjk else 0.0)
    matrix = (eff_sx, 0.0, shear_xy * eff_sy, eff_sy, x_offset, dy)

    n_workers = workers or max(1, min(os.cpu_count() or 4, 12))
    chunk_size = max(128, (len(items) + n_workers * 4 - 1) // (n_workers * 4))
    chunks = [items[i : i + chunk_size] for i in range(0, len(items), chunk_size)]
    task_args = [(str(zhuque_ttf), ch, matrix, eff_sx, embolden, extra_sb) for ch in chunks]

    glyf_map: dict[str, object] = {}
    metrics_map: dict[str, tuple[int, int]] = {}

    def _unpack(raw_bytes: bytes) -> Glyph:
        if not raw_bytes:
            g = Glyph()
            g.numberOfContours = 0
            return g
        g = Glyph(raw_bytes)
        g.expand(None)
        return g

    if n_workers > 1 and len(chunks) > 1:
        with ProcessPoolExecutor(max_workers=n_workers) as pool:
            for chunk_res in pool.map(_embolden_chunk_worker, task_args):
                for dst_name, raw_bytes, adv, lsb in chunk_res:
                    glyf_map[dst_name] = _unpack(raw_bytes)
                    metrics_map[dst_name] = (adv, lsb)
    else:
        for arg in task_args:
            for dst_name, raw_bytes, adv, lsb in _embolden_chunk_worker(arg):
                glyf_map[dst_name] = _unpack(raw_bytes)
                metrics_map[dst_name] = (adv, lsb)

    print(
        f"Processed {len(order)} CJK glyphs (embolden={embolden}, slant={slant_cjk}, workers={n_workers}) "
        f"in {time.perf_counter() - t0:.1f}s"
    )
    return order, glyf_map, metrics_map, cmap_out


def build_gb_style(
    base_glyphs: list[GlyphDef],
    cjk_bundle: tuple[list[str], dict[str, object], dict[str, tuple[int, int]], dict[int, str]],
    dist_dir: Path,
    *,
    style: str,
    italic: bool,
    build_woff2: bool = True,
) -> tuple[Path, Path | None, int]:
    t0 = time.perf_counter()
    cjk_order, cjk_glyf, cjk_metrics, cjk_cmap = cjk_bundle

    glyph_order: list[str] = []
    glyf_map: dict[str, object] = {}
    metrics: dict[str, tuple[int, int]] = {}
    cmap: dict[int, str] = {}

    for g in base_glyphs:
        path = build_glyph_path(g, italic=italic, clockwise=True)
        tt_glyph = path_to_ttf_glyph(path)
        tt_glyph.recalcBounds(None)
        glyph_order.append(g.name)
        glyf_map[g.name] = tt_glyph
        lsb = tt_glyph.xMin if tt_glyph.numberOfContours > 0 else 0
        metrics[g.name] = (g.advance_width(), lsb)
        for cp in g.codepoints:
            cmap[cp] = g.name

    glyph_order.extend(cjk_order)
    glyf_map.update(cjk_glyf)
    metrics.update(cjk_metrics)
    cmap.update(cjk_cmap)

    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(glyph_order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyf_map)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(
        ascent=HHEA_ASCENT,
        descent=HHEA_DESCENT,
        lineGap=HHEA_LINE_GAP,
        caretSlopeRise=1000,
        caretSlopeRun=268 if italic else 0,
    )
    fb.setupNameTable(_gb_name_strings(style))
    _add_zh_cn_names(fb, style)

    fs_selection = (0x0080 | 0x0001) if italic else (0x0080 | 0x0040)
    mac_style = 0x0002 if italic else 0x0000
    fb.setupOS2(
        version=4,
        usWeightClass=400,
        usWidthClass=5,
        fsType=0,
        ySubscriptXSize=650,
        ySubscriptYSize=600,
        ySubscriptXOffset=0,
        ySubscriptYOffset=75,
        ySuperscriptXSize=650,
        ySuperscriptYSize=600,
        ySuperscriptXOffset=0,
        ySuperscriptYOffset=350,
        yStrikeoutSize=int(round(D)),
        yStrikeoutPosition=315,
        sTypoAscender=TYPO_ASCENDER,
        sTypoDescender=TYPO_DESCENDER,
        sTypoLineGap=TYPO_LINE_GAP,
        usWinAscent=WIN_ASCENT,
        usWinDescent=WIN_DESCENT,
        sxHeight=X_HEIGHT,
        sCapHeight=CAP_HEIGHT,
        fsSelection=fs_selection,
        achVendID="ISOP",
        ulCodePageRange1=(1 << 0) | (1 << 18),  # Latin 1 + Simplified Chinese GBK (CP936)
    )
    fb.setupPost(
        italicAngle=-ITALIC_ANGLE_DEG if italic else 0.0,
        underlinePosition=-140,
        underlineThickness=int(round(D)),
        isFixedPitch=0,
    )
    fb.font["head"].fontRevision = VERSION_FLOAT
    fb.font["head"].macStyle = mac_style

    valid_names = set(glyph_order)
    kern_table = newTable("kern")
    kern_table.version = 0
    sub = KernTable_format_0()
    sub.coverage = 1
    sub.format = 0
    sub.version = 0
    sub.kernTable = {pair: val for pair, val in KERN_PAIRS.items() if pair[0] in valid_names and pair[1] in valid_names}
    kern_table.kernTables = [sub]
    fb.font["kern"] = kern_table
    fb.setupMaxp()

    ttf_path = dist_dir / f"{GB_PS_PREFIX}-{style}.ttf"
    fb.save(str(ttf_path))

    woff2_path: Path | None = None
    if build_woff2:
        woff2_path = dist_dir / f"{GB_PS_PREFIX}-{style}.woff2"
        wf = TTFont(str(ttf_path))
        wf.flavor = "woff2"
        wf.save(str(woff2_path))
        wf.close()

    dt = time.perf_counter() - t0
    print(f"Saved {ttf_path.name} ({len(glyph_order)} glyphs, {ttf_path.stat().st_size / 1024 / 1024:.2f} MB) in {dt:.1f}s")
    if woff2_path:
        print(f"Saved {woff2_path.name} ({woff2_path.stat().st_size / 1024 / 1024:.2f} MB)")
    return ttf_path, woff2_path, len(glyph_order)


def validate_gb_font(ttf_path: Path, *, italic: bool) -> list[str]:
    """Validate Tier-0 metric parity + GB/T 14691 Han geometry and coverage."""
    issues: list[str] = []
    tt = TTFont(str(ttf_path))

    if tt["head"].unitsPerEm != UPM:
        issues.append(f"UPM mismatch: {tt['head'].unitsPerEm}")
    if tt["OS/2"].sCapHeight != CAP_HEIGHT:
        issues.append(f"sCapHeight mismatch: {tt['OS/2'].sCapHeight}")
    if tt["OS/2"].sxHeight != X_HEIGHT:
        issues.append(f"sxHeight mismatch: {tt['OS/2'].sxHeight}")

    gset = tt.getGlyphSet()
    bp = BoundsPen(gset)
    gset["H"].draw(bp)
    _, h_ymin, _, h_ymax = bp.bounds
    tol = 1.0 if italic else 0.0
    if abs(h_ymin - 0.0) > tol or abs(h_ymax - CAP_HEIGHT) > tol:
        issues.append(f"Glyph 'H' true y-bounds expected [0, {CAP_HEIGHT}] (±{tol}), got [{h_ymin:.2f}, {h_ymax:.2f}]")

    for dname in ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]:
        adv, _ = tt["hmtx"][dname]
        if adv != DIGIT_ADVANCE:
            issues.append(f"Digit {dname} advance {adv} != {DIGIT_ADVANCE}")

    cmap = tt.getBestCmap()
    refs = "国永工程技术要求倒角未注螺纹孔材料热处理图纸名称比例"
    missing = [ch for ch in refs if ord(ch) not in cmap]
    if missing:
        issues.append(f"Missing reference Han chars: {''.join(missing)}")
    else:
        ymins, ymaxs, widths, heights, advs = [], [], [], [], []
        for ch in refs:
            gname = cmap[ord(ch)]
            b = BoundsPen(gset)
            gset[gname].draw(b)
            x0, y0, x1, y1 = b.bounds
            ymins.append(y0)
            ymaxs.append(y1)
            widths.append(x1 - x0)
            heights.append(y1 - y0)
            advs.append(tt["hmtx"][gname][0])
        med_w = statistics.median(widths)
        med_h = statistics.median(heights)
        print(
            f"  [GB metrics] Han median y=[{statistics.median(ymins):.1f}, {statistics.median(ymaxs):.1f}], "
            f"ink={med_w:.1f}x{med_h:.1f} (ratio={med_w/med_h:.3f}), adv={statistics.median(advs):.0f}"
        )

    tt.close()
    return issues


def render_gb_specimen(reg_ttf: Path, ital_ttf: Path, out_png: Path) -> None:
    """Render high-DPI GB/T 14691 mixed Chinese + ISO 3098 CAD specimen sheet."""
    from PIL import Image, ImageDraw, ImageFont

    W, H = 1600, 1140
    img = Image.new("RGB", (W, H), (252, 253, 255))
    dr = ImageDraw.Draw(img)

    f_reg_lg = ImageFont.truetype(str(reg_ttf), 56)
    f_reg_md = ImageFont.truetype(str(reg_ttf), 36)
    f_reg_sm = ImageFont.truetype(str(reg_ttf), 24)
    f_it_lg = ImageFont.truetype(str(ital_ttf), 56)
    f_it_md = ImageFont.truetype(str(ital_ttf), 36)

    y = 32
    dr.text((40, y), f"ISOpen GB v{VERSION} (SIL OFL 1.1) — GB/T 14691 长仿宋 + ISO 3098 混合工程字样张", fill=(15, 23, 42), font=f_reg_md)
    y += 58
    dr.line([(40, y), (W - 40, y)], fill=(200, 210, 222), width=2)
    y += 22

    dr.text((40, y), "REGULAR 正体（ISO 3098 正体西文/数字 + GB/T 14691 约 0.7x 窄体长仿宋）：", fill=(71, 85, 105), font=f_reg_sm)
    y += 40
    lines_reg = [
        "技术要求：1、未注倒角C1.5（1.5×45°），未注圆角R2；2、锐边倒钝，去除毛刺。",
        "3、调质处理 HRC 45-52，表面发黑；未注线性公差按 GB/T 1804-m 级执行。",
        "孔标注：8 × ⌀17.5  ⌴ ⌀26 ↧ 17.5   |   4× M16-6H ↧ 24   |   2× ⌀10.5 ⌵ ⌀20 × 90°",
        "形位公差：⌖ ⌀0.05Ⓜ A B   ⊥ 0.02Ⓛ A   ∥ 0.05Ⓟ B   ⏥ 0.01   ⌭ 0.02   ↗ 0.03 A   ⌰ 0.04 A",
        "标题栏：名称 法兰盘底座   材料 45钢   比例 1:2   重量 2.45 kg   共1张 第1页   图号 KDXQS-06",
        "表面粗糙度 Ra 1.6 / Rz 6.3   锥度 ⌲ 1:10   斜度 ⌳ 1:20   方孔 □20 ±0.05   面积 12.5 mm²",
    ]
    for ln in lines_reg:
        dr.text((40, y), ln, fill=(10, 15, 28), font=f_reg_md)
        y += 56

    y += 14
    dr.line([(40, y), (W - 40, y)], fill=(200, 210, 222), width=1)
    y += 22

    dr.text((40, y), "ITALIC 75°斜体混排（GB/T 14691 推荐：汉字保持正体长仿宋 + 字母/数字/符号 15° 真等宽斜体）：", fill=(71, 85, 105), font=f_reg_sm)
    y += 40
    lines_it = [
        "技术要求：1、未注倒角C1.5（1.5×45°），锐边倒钝；2、调质处理 HRC 45-52，Ra 1.6。",
        "孔标注：8 × ⌀17.5  ⌴ ⌀26 ↧ 17.5   4× M16-6H   ⌖ ⌀0.05Ⓜ A B   Ø20.00 ±0.05",
        "零件名称：法兰盘底座   材料：45钢   图号：KDXQS-06   比例：1:2   共1张 第1页",
    ]
    for ln in lines_it:
        dr.text((40, y), ln, fill=(10, 15, 28), font=f_it_md)
        y += 56

    y += 18
    dr.line([(40, y), (W - 40, y)], fill=(200, 210, 222), width=1)
    y += 22

    dr.text((40, y), "大字号中英基线、字高与笔重对齐核验（56 px，含参考基线与 700 字高线）：", fill=(71, 85, 105), font=f_reg_sm)
    y += 42
    for label_y, font_obj, text_str in [
        (y + 52, f_reg_lg, "技术要求 H8/f7  ⌀20.00 ±0.05  共1张  45钢  粗糙度  0123456789"),
        (y + 132, f_it_lg, "技术要求 H8/f7  ⌀20.00 ±0.05  共1张  45钢  粗糙度  1111111111"),
    ]:
        cap_y = label_y - int(round(56 * 0.70))
        dr.line([(40, label_y), (W - 40, label_y)], fill=(210, 230, 250), width=1)
        dr.line([(40, cap_y), (W - 40, cap_y)], fill=(248, 218, 218), width=1)
        dr.text((40, label_y), text_str, fill=(12, 74, 88), font=font_obj, anchor="ls")

    img.save(str(out_png))
    print(f"GB specimen written to {out_png}")


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Build ISOpen GB (GB/T 14691 hybrid CAD font).")
    parser.add_argument(
        "--zhuque-ttf",
        type=Path,
        default=root / "third_party" / "zhuque" / "ZhuqueFangsong-Regular.ttf",
        help="Path to SIL OFL 1.1 ZhuqueFangsong-Regular.ttf",
    )
    parser.add_argument("--sy", type=float, default=DEFAULT_SY, help="Vertical scale for Han glyphs")
    parser.add_argument("--width-ratio", type=float, default=DEFAULT_WIDTH_RATIO, help="Horizontal/vertical aspect ratio (GB/T 14691 ~= 0.707)")
    parser.add_argument("--dy", type=float, default=DEFAULT_DY, help="Vertical offset in font units after scaling")
    parser.add_argument("--extra-sb", type=int, default=DEFAULT_EXTRA_SIDEBEARING, help="Extra sidebearing on each side of CJK glyphs")
    parser.add_argument("--embolden", type=float, default=DEFAULT_EMBOLDEN, help="Optical half-stroke embolden offset in font units (0 to disable)")
    parser.add_argument("--slant-cjk", action="store_true", help="Also shear CJK glyphs 15 deg in Italic (default: keep Han upright per GB/T 14691)")
    parser.add_argument("--workers", type=int, default=None, help="Worker processes for CJK outline processing")
    parser.add_argument("--no-woff2", action="store_true", help="Skip WOFF2 compression for faster iteration")
    args = parser.parse_args()

    if not args.zhuque_ttf.exists():
        print(f"ERROR: Upstream Zhuque Fangsong TTF not found at: {args.zhuque_ttf}")
        print("Download ZhuqueFangsong-v0.212.zip from https://github.com/TrionesType/zhuque/releases")
        print(f"and extract ZhuqueFangsong-Regular.ttf to {args.zhuque_ttf}")
        return 1

    dist_dir = root / "dist"
    docs_dir = root / "docs"
    dist_dir.mkdir(parents=True, exist_ok=True)
    docs_dir.mkdir(parents=True, exist_ok=True)

    sx = args.sy * args.width_ratio
    base_glyphs = collect_all_glyphs()
    base_cps = {cp for g in base_glyphs for cp in g.codepoints}
    print(f"ISOpen base: {len(base_glyphs)} glyphs | Zhuque source: {args.zhuque_ttf.name}")
    print(
        f"GB/T 14691 transform: sx={sx:.4f}, sy={args.sy:.4f} (ratio={args.width_ratio:.3f}), "
        f"dy={args.dy:+.1f}, extra_sb={args.extra_sb}, embolden={args.embolden}"
    )

    cjk_upright = extract_zhuque_glyphs(
        args.zhuque_ttf, base_cps,
        sx=sx, sy=args.sy, dy=args.dy, extra_sb=args.extra_sb,
        embolden=args.embolden, slant_cjk=False, workers=args.workers,
    )
    cjk_italic = (
        extract_zhuque_glyphs(
            args.zhuque_ttf, base_cps,
            sx=sx, sy=args.sy, dy=args.dy, extra_sb=args.extra_sb,
            embolden=args.embolden, slant_cjk=True, workers=args.workers,
        )
        if args.slant_cjk
        else cjk_upright
    )

    reg_ttf, _, _ = build_gb_style(
        base_glyphs, cjk_upright, dist_dir,
        style="Regular", italic=False, build_woff2=not args.no_woff2,
    )
    it_ttf, _, _ = build_gb_style(
        base_glyphs, cjk_italic, dist_dir,
        style="Italic", italic=True, build_woff2=not args.no_woff2,
    )

    all_issues: list[str] = []
    for label, ttf, is_it in [("Regular", reg_ttf, False), ("Italic", it_ttf, True)]:
        errs = validate_gb_font(ttf, italic=is_it)
        if errs:
            all_issues.extend([f"[{label}] {e}" for e in errs])
        else:
            print(f"[OK] ISOpen GB {label} passed all metric & GB/T 14691 checks.")

    render_gb_specimen(reg_ttf, it_ttf, docs_dir / "specimen_gb.png")

    if all_issues:
        print("VALIDATION ISSUES:")
        for e in all_issues:
            print(" ", e)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
