"""Build ISOpen Regular and 15-deg Italic fonts (.ttf, .otf, .woff2) and specimens."""

from __future__ import annotations

import math
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.areaPen import AreaPen
from fontTools.ttLib import TTFont

from .engine import (
    Arc,
    Cubic,
    GlyphDef,
    Poly,
    _arc_to_cubics,
    build_glyph_path,
    path_to_cff_charstring,
    path_to_ttf_glyph,
)
from .font_tables import configure_common_tables, validate_metrics
from .glyphs import collect_all_glyphs
from .metrics import (
    FAMILY_NAME,
    ITALIC_ANGLE_DEG,
    UPM,
    VERSION,
    D,
)


def _name_strings(style: str) -> dict[str, str]:
    full = f"{FAMILY_NAME} {style}" if style != "Regular" else FAMILY_NAME
    ps = f"{FAMILY_NAME}-{style}"
    return {
        "copyright": "Copyright (c) 2026 ISOpen Project Authors (https://github.com/cndyx/isopen). Licensed under SIL OFL 1.1.",
        "familyName": FAMILY_NAME,
        "styleName": style,
        "uniqueFontIdentifier": f"{VERSION};ISOP;{ps}",
        "fullName": full,
        "version": f"Version {VERSION}",
        "psName": ps,
        "manufacturer": "ISOpen Project Authors",
        "designer": "ISOpen Project Authors",
        "description": "Clean-room parametric ISO 3098 Type B technical lettering font for CAD drawings.",
        "vendorURL": "https://github.com/cndyx/isopen",
        "designerURL": "https://github.com/cndyx/isopen",
        "licenseDescription": "SIL Open Font License, Version 1.1",
        "licenseInfoURL": "https://openfontlicense.org",
        "sampleText": "8 × ⌀17.5 ⌴ ⌀26 ↧ 17.5   ⌖ ⌀0.05 A B   Ø20 ±0.05",
    }


def build_style(glyphs: list[GlyphDef], dist_dir: Path, *, style: str, italic: bool) -> tuple[Path, Path, Path]:
    glyph_order = [g.name for g in glyphs]
    cmap: dict[int, str] = {}
    for g in glyphs:
        for cp in g.codepoints:
            cmap[cp] = g.name

    # --- Build TrueType (.ttf) ---
    fb_ttf = FontBuilder(UPM, isTTF=True)
    fb_ttf.setupGlyphOrder(glyph_order)
    glyf_map = {}
    ttf_metrics: dict[str, tuple[int, int]] = {}
    for g in glyphs:
        path = build_glyph_path(g, italic=italic, clockwise=True)
        tt_glyph = path_to_ttf_glyph(path)
        tt_glyph.recalcBounds(None)
        glyf_map[g.name] = tt_glyph
        lsb = tt_glyph.xMin if tt_glyph.numberOfContours > 0 else 0
        ttf_metrics[g.name] = (g.advance_width(), lsb)

    fb_ttf.setupGlyf(glyf_map)
    configure_common_tables(fb_ttf, cmap, ttf_metrics, names=_name_strings(style), italic=italic)
    fb_ttf.setupMaxp()

    ttf_path = dist_dir / f"{FAMILY_NAME}-{style}.ttf"
    fb_ttf.save(str(ttf_path))

    # --- Build WOFF2 (.woff2) from TTF ---
    woff2_path = dist_dir / f"{FAMILY_NAME}-{style}.woff2"
    wf = TTFont(str(ttf_path))
    wf.flavor = "woff2"
    wf.save(str(woff2_path))
    wf.close()

    # --- Build OpenType CFF (.otf) ---
    fb_otf = FontBuilder(UPM, isTTF=False)
    fb_otf.setupGlyphOrder(glyph_order)
    charstrings = {}
    otf_metrics: dict[str, tuple[int, int]] = {}
    # First build charstrings with empty private dict (FontBuilder attaches private dict)
    for g in glyphs:
        path = build_glyph_path(g, italic=italic, clockwise=False)
        adv = g.advance_width()
        cs = path_to_cff_charstring(path, adv, None)
        charstrings[g.name] = cs
        b = path.bounds
        lsb = round(b[0]) if b is not None else 0
        otf_metrics[g.name] = (adv, lsb)

    ps_name = f"{FAMILY_NAME}-{style}"
    fb_otf.setupCFF(
        psName=ps_name,
        fontInfo={
            "FullName": f"{FAMILY_NAME} {style}" if style != "Regular" else FAMILY_NAME,
            "FamilyName": FAMILY_NAME,
            "Weight": "Regular",
            "ItalicAngle": -ITALIC_ANGLE_DEG if italic else 0,
            "UnderlinePosition": -140,
            "UnderlineThickness": round(D),
            "version": VERSION,
        },
        charStringsDict=charstrings,
        privateDict={"defaultWidthX": 0, "nominalWidthX": 0},
    )
    configure_common_tables(fb_otf, cmap, otf_metrics, names=_name_strings(style), italic=italic)
    fb_otf.setupMaxp()

    otf_path = dist_dir / f"{FAMILY_NAME}-{style}.otf"
    fb_otf.save(str(otf_path))

    return ttf_path, otf_path, woff2_path


def validate_font(ttf_path: Path, otf_path: Path, *, italic: bool) -> list[str]:
    """Run strict automated metric, contour, winding, and SolidCraft compatibility checks."""
    tt = TTFont(str(ttf_path))
    issues = validate_metrics(tt, italic=italic)
    gset = tt.getGlyphSet()

    # 4. Non-empty glyph net winding (TTF net area must be < 0 = CW outer)
    for name in tt.getGlyphOrder():
        if name == "space":
            continue
        ap = AreaPen(gset)
        gset[name].draw(ap)
        if ap.value >= -100:
            issues.append(f"TTF {name} invalid net area {ap.value:.1f} (expected < 0)")

    tt.close()

    # 5. OTF round-trip & CCW winding check
    ot = TTFont(str(otf_path))
    ogset = ot.getGlyphSet()
    for name in ot.getGlyphOrder():
        if name == "space":
            continue
        ap = AreaPen(ogset)
        ogset[name].draw(ap)
        if ap.value <= 100:
            issues.append(f"OTF {name} invalid net area {ap.value:.1f} (expected > 0)")
    ot.close()

    return issues


def validate_skeleton_continuity(glyphs: list[GlyphDef]) -> list[str]:
    """Fail if any unjoined primitive endpoint sits suspiciously close (0.005..0.22g) to another primitive."""
    issues: list[str] = []
    for g in glyphs:
        pts: list[tuple[int, tuple[float, float]]] = []
        for idx, prim in enumerate(g.prims):
            if isinstance(prim, Poly) and not prim.closed and len(prim.pts) >= 2:
                pts.append((idx, prim.pts[0]))
                pts.append((idx, prim.pts[-1]))
            elif isinstance(prim, Arc) and abs(prim.a1 - prim.a0) < 359.9:
                segs = _arc_to_cubics(prim.cx, prim.cy, prim.rx, prim.ry, prim.a0, prim.a1)
                if segs:
                    pts.append((idx, segs[0][0]))
                    pts.append((idx, segs[-1][3]))
            elif isinstance(prim, Cubic):
                pts.append((idx, prim.p0))
                pts.append((idx, prim.p3))
        # For each endpoint, check distance to its nearest endpoint on a DIFFERENT primitive.
        # If it already cleanly meets another primitive (min_d <= 0.005), it is properly joined.
        for i, (pi, pti) in enumerate(pts):
            best_d = 999.0
            best_pj = -1
            for j, (pj, ptj) in enumerate(pts):
                if pi == pj:
                    continue
                d = math.hypot(pti[0] - ptj[0], pti[1] - ptj[1])
                if d < best_d:
                    best_d = d
                    best_pj = pj
            if 0.005 < best_d < 0.22:
                issues.append(
                    f"[Skeleton] {g.name}: near-miss join seam dist={best_d:.4f}g "
                    f"({best_d * D:.1f}u) between prim#{pi} and prim#{best_pj}"
                )
    return issues


def render_specimens(reg_ttf: Path, ital_ttf: Path, glyphs: list[GlyphDef], docs_dir: Path) -> None:
    """Render high-DPI specimen PNGs for visual QA and documentation."""
    from PIL import Image, ImageDraw, ImageFont

    # --- 1. Complete Glyph Grid Specimen (Regular) ---
    printable = [g for g in glyphs if g.codepoints and g.codepoints[0] != 0x0020]
    cols = 16
    rows = (len(printable) + cols - 1) // cols
    cell_w, cell_h = 92, 108
    pad = 28
    W = pad * 2 + cols * cell_w
    H = pad * 2 + 54 + rows * cell_h
    img = Image.new("RGB", (W, H), (255, 255, 255))
    dr = ImageDraw.Draw(img)

    f_glyph = ImageFont.truetype(str(reg_ttf), 56)
    f_title = ImageFont.truetype(str(reg_ttf), 26)
    f_small = ImageFont.load_default()

    dr.text((pad, pad), f"{FAMILY_NAME} v{VERSION} Regular — Full Glyph Contact Sheet ({len(printable)} glyphs)", fill=(20, 28, 40), font=f_title)

    y0 = pad + 50
    for idx, g in enumerate(printable):
        r, c = divmod(idx, cols)
        x = pad + c * cell_w
        y = y0 + r * cell_h
        dr.rectangle([x, y, x + cell_w - 4, y + cell_h - 4], outline=(228, 232, 238), width=1)
        # Draw subtle baseline & cap-height guide lines
        ch = chr(g.codepoints[0])
        # Anchor 'ls' = left-baseline in Pillow >= 8.0
        base_y = y + 66
        cap_y = base_y - round(56 * 0.70)
        x_y = base_y - round(56 * 0.49)
        dr.line([(x + 6, base_y), (x + cell_w - 10, base_y)], fill=(220, 234, 250), width=1)
        dr.line([(x + 6, cap_y), (x + cell_w - 10, cap_y)], fill=(245, 224, 224), width=1)
        dr.line([(x + 6, x_y), (x + cell_w - 10, x_y)], fill=(235, 242, 235), width=1)

        bbox = dr.textbbox((0, 0), ch, font=f_glyph, anchor="ls")
        gw = bbox[2] - bbox[0]
        gx = x + (cell_w - 4 - gw) // 2 - bbox[0]
        dr.text((gx, base_y), ch, fill=(15, 23, 42), font=f_glyph, anchor="ls")
        dr.text((x + 6, y + cell_h - 20), f"U+{g.codepoints[0]:04X}", fill=(120, 130, 145), font=f_small)

    img.save(str(docs_dir / "specimen_grid.png"))

    # --- 2. Engineering CAD Callout & Comparison Specimen (Regular vs 15-deg Italic) ---
    W2, H2 = 1520, 1040
    img2 = Image.new("RGB", (W2, H2), (252, 253, 255))
    dr2 = ImageDraw.Draw(img2)

    f_reg_lg = ImageFont.truetype(str(reg_ttf), 54)
    f_reg_md = ImageFont.truetype(str(reg_ttf), 36)
    f_reg_sm = ImageFont.truetype(str(reg_ttf), 24)
    f_it_lg = ImageFont.truetype(str(ital_ttf), 54)
    f_it_md = ImageFont.truetype(str(ital_ttf), 36)

    y = 32
    dr2.text((40, y), f"{FAMILY_NAME} v{VERSION} (SIL OFL 1.1) — ISO 3098 Type B Specimen", fill=(15, 23, 42), font=f_reg_md)
    y += 58
    dr2.line([(40, y), (W2 - 40, y)], fill=(200, 210, 222), width=2)
    y += 22

    # Upright block
    dr2.text((40, y), "REGULAR (UPRIGHT, d = 0.1h, capHeight = 700 / 1000 UPM):", fill=(71, 85, 105), font=f_reg_sm)
    y += 38
    lines_reg = [
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        "abcdefghijklmnopqrstuvwxyz",
        "0123456789   +-*/=()[]{}<>:;,.'\"!?@#%&\\|~^_",
        "8 × ⌀17.5  ⌴ ⌀26 ↧ 17.5   4×M16-6H   Ø20 ±0.05",
        "⌖ ⌀0.05Ⓜ A B   ⊥ 0.02 A   ∥ 0.05 B   ⏥ 0.01   ⌭ 0.02   ↗ 0.03 A   ⌰ 0.04 A",
        "HRC 45-52   Ra 3.2   ⌲ 1:6   C2 (2×45°)   □20   ±0.2 mm   12.5 mm²   ⒺⒻⒾⓁⓂⓅⓇⓈⓉⓊ",
        "Δ Ω Φ Σ Π Θ Λ   α β γ δ ε θ λ μ π ρ σ τ φ ω   Ä Ö Ü ß É Ç Ñ Å",
    ]
    for ln in lines_reg:
        dr2.text((40, y), ln, fill=(10, 15, 28), font=f_reg_md)
        y += 54

    y += 14
    dr2.line([(40, y), (W2 - 40, y)], fill=(200, 210, 222), width=1)
    y += 22

    # 15-deg Italic block
    dr2.text((40, y), "ITALIC (15° SLANT, EQUAL-WIDTH STROKE AFTER SHEAR):", fill=(71, 85, 105), font=f_reg_sm)
    y += 38
    lines_it = [
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ   0123456789",
        "abcdefghijklmnopqrstuvwxyz   Ø20 ±0.05   8 × ⌀17.5 ⌴ ⌀26 ↧ 17.5",
        "⌖ ⌀0.05 A B   HRC 45-52   Ra 3.2   4×M6-6H   1:6   C2 (2×45°)",
    ]
    for ln in lines_it:
        dr2.text((40, y), ln, fill=(10, 15, 28), font=f_it_md)
        y += 54

    y += 18
    dr2.line([(40, y), (W2 - 40, y)], fill=(200, 210, 222), width=1)
    y += 22

    # Large side-by-side detail check (Regular + Italic + Tabular digit alignment)
    dr2.text((40, y), "LARGE DETAIL & TABULAR DIGIT ALIGNMENT CHECK:", fill=(71, 85, 105), font=f_reg_sm)
    y += 40
    dr2.text((40, y), "⌀20.00 ±0.05   KDXQS-06   1:6", fill=(12, 85, 95), font=f_reg_lg)
    dr2.text((880, y), "0123456789", fill=(15, 23, 42), font=f_reg_lg)
    y += 72
    dr2.text((40, y), "⌀20.00 ±0.05   KDXQS-06   1:6", fill=(12, 85, 95), font=f_it_lg)
    dr2.text((880, y), "1111111111", fill=(15, 23, 42), font=f_reg_lg)

    img2.save(str(docs_dir / "specimen_cad.png"))


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    dist_dir = root / "dist"
    docs_dir = root / "docs"
    dist_dir.mkdir(parents=True, exist_ok=True)
    docs_dir.mkdir(parents=True, exist_ok=True)

    glyphs = collect_all_glyphs()
    print(f"Collected {len(glyphs)} glyphs.")

    reg_ttf, reg_otf, reg_woff2 = build_style(glyphs, dist_dir, style="Regular", italic=False)
    it_ttf, it_otf, it_woff2 = build_style(glyphs, dist_dir, style="Italic", italic=True)

    all_issues: list[str] = validate_skeleton_continuity(glyphs)
    if not all_issues:
        print("[OK] Skeleton continuity check passed (0 join seams).")
    for label, ttf, otf, is_it in [
        ("Regular", reg_ttf, reg_otf, False),
        ("Italic", it_ttf, it_otf, True),
    ]:
        errs = validate_font(ttf, otf, italic=is_it)
        if errs:
            all_issues.extend([f"[{label}] {e}" for e in errs])
        else:
            print(f"[OK] {label} passed all metric, winding & tabular checks.")

    for p in [reg_ttf, reg_otf, reg_woff2, it_ttf, it_otf, it_woff2]:
        print(f"  {p.name:30s} {p.stat().st_size / 1024:6.1f} KB")

    render_specimens(reg_ttf, it_ttf, glyphs, docs_dir)
    print(f"Specimens written to {docs_dir}")

    if all_issues:
        print("VALIDATION ISSUES:")
        for e in all_issues:
            print(" ", e)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
