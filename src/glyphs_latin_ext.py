"""Essential European Latin-1 accented letters for ISO/DIN/EU CAD drawings.

Built cleanly by composing diacritics onto the base ASCII GlyphDefs.
"""

from __future__ import annotations

from .engine import GlyphDef, arc, arc_pt, circle, compose_glyphs, cubic, dot, line
from .metrics import OV


def build_latin_ext_glyphs(by_name: dict[str, GlyphDef]) -> list[GlyphDef]:
    out: list[GlyphDef] = []

    def add_diaeresis(base_name: str, name: str, cp: int, y_dot: float):
        b = by_name[base_name]
        cx = b.width_g / 2.0
        sp = min(1.3, max(0.95, b.width_g * 0.28))
        out.append(
            compose_glyphs(
                b,
                [dot(cx - sp, y_dot, radius_scale=0.55), dot(cx + sp, y_dot, radius_scale=0.55)],
                name=name,
                codepoints=(cp,),
            )
        )

    def add_acute(base_name: str, name: str, cp: int, y0: float):
        b = by_name[base_name]
        cx = b.width_g / 2.0
        out.append(compose_glyphs(b, [line(cx - 0.5, y0, cx + 0.9, y0 + 1.5)], name=name, codepoints=(cp,)))

    def add_grave(base_name: str, name: str, cp: int, y0: float):
        b = by_name[base_name]
        cx = b.width_g / 2.0
        out.append(compose_glyphs(b, [line(cx - 0.9, y0 + 1.5, cx + 0.5, y0)], name=name, codepoints=(cp,)))

    def add_circumflex(base_name: str, name: str, cp: int, y0: float):
        b = by_name[base_name]
        cx = b.width_g / 2.0
        out.append(
            compose_glyphs(
                b,
                [line(cx - 1.2, y0, cx, y0 + 1.4), line(cx, y0 + 1.4, cx + 1.2, y0)],
                name=name,
                codepoints=(cp,),
            )
        )

    def add_tilde(base_name: str, name: str, cp: int, y0: float):
        b = by_name[base_name]
        cx = b.width_g / 2.0
        out.append(
            compose_glyphs(
                b,
                [
                    cubic((cx - 1.5, y0), (cx - 0.8, y0 + 1.1), (cx - 0.3, y0 + 0.9), (cx, y0 + 0.3)),
                    cubic((cx, y0 + 0.3), (cx + 0.3, y0 - 0.3), (cx + 0.8, y0 - 0.5), (cx + 1.5, y0 + 0.6)),
                ],
                name=name,
                codepoints=(cp,),
            )
        )

    def add_ring(base_name: str, name: str, cp: int, yc: float):
        b = by_name[base_name]
        cx = b.width_g / 2.0
        out.append(compose_glyphs(b, [circle(cx, yc, 0.95, stroke_scale=0.88)], name=name, codepoints=(cp,)))

    # German umlauts (DIN) + Eszett ß
    for b, n, cp in [("A", "Adieresis", 0x00C4), ("O", "Odieresis", 0x00D6), ("U", "Udieresis", 0x00DC)]:
        add_diaeresis(b, n, cp, 11.1)
    for b, n, cp in [("a", "adieresis", 0x00E4), ("o", "odieresis", 0x00F6), ("u", "udieresis", 0x00FC)]:
        add_diaeresis(b, n, cp, 8.2)

    _ss_top = arc_pt(2.0, 7.0, 2.0, 2.0 + OV, -50)
    _ss_bot = arc_pt(2.2, 2.45 - OV / 2, 2.2, 2.45 + OV / 2, -110)
    out.append(
        GlyphDef(
            name="germandbls",
            codepoints=(0x00DF,),
            width_g=4.4,
            prims=(
                line(0.0, 0.0, 0.0, 7.0),
                arc(2.0, 7.0, 2.0, 2.0 + OV, -50, 180),
                cubic(_ss_top, (2.7, 5.0), (2.1, 4.9), (1.7, 4.9)),
                line(1.7, 4.9, 2.2, 4.9),
                arc(2.2, 2.45 - OV / 2, 2.2, 2.45 + OV / 2, -110, 90),
                line(1.0, _ss_bot[1], _ss_bot[0], _ss_bot[1]),
            ),
        )
    )

    # French / Spanish / Nordic common accents
    for b, n, cp in [
        ("A", "Aacute", 0x00C1),
        ("E", "Eacute", 0x00C9),
        ("I", "Iacute", 0x00CD),
        ("O", "Oacute", 0x00D3),
        ("U", "Uacute", 0x00DA),
    ]:
        add_acute(b, n, cp, 10.4)
    for b, n, cp in [
        ("a", "aacute", 0x00E1),
        ("e", "eacute", 0x00E9),
        ("o", "oacute", 0x00F3),
        ("u", "uacute", 0x00FA),
    ]:
        add_acute(b, n, cp, 7.5)
    # dotless i with acute/grave/circumflex
    dotless_i = GlyphDef(name="dotlessi", codepoints=(0x0131,), width_g=0.0, prims=(line(0.0, 0.0, 0.0, 6.0),), lsb_g=1.1, rsb_g=1.1)
    out.append(dotless_i)
    out.append(compose_glyphs(dotless_i, [line(-0.5, 7.5, 0.9, 9.0)], name="iacute", codepoints=(0x00ED,)))
    out.append(compose_glyphs(dotless_i, [line(-0.9, 9.0, 0.5, 7.5)], name="igrave", codepoints=(0x00EC,)))
    out.append(
        compose_glyphs(
            dotless_i,
            [line(-1.1, 7.5, 0.0, 8.9), line(0.0, 8.9, 1.1, 7.5)],
            name="icircumflex",
            codepoints=(0x00EE,),
        )
    )

    for b, n, cp in [("A", "Agrave", 0x00C0), ("E", "Egrave", 0x00C8), ("U", "Ugrave", 0x00D9)]:
        add_grave(b, n, cp, 10.4)
    for b, n, cp in [("a", "agrave", 0x00E0), ("e", "egrave", 0x00E8), ("u", "ugrave", 0x00F9)]:
        add_grave(b, n, cp, 7.5)

    for b, n, cp in [("A", "Acircumflex", 0x00C2), ("E", "Ecircumflex", 0x00CA), ("O", "Ocircumflex", 0x00D4)]:
        add_circumflex(b, n, cp, 10.4)
    for b, n, cp in [("a", "acircumflex", 0x00E2), ("e", "ecircumflex", 0x00EA), ("o", "ocircumflex", 0x00F4)]:
        add_circumflex(b, n, cp, 7.5)

    add_tilde("N", "Ntilde", 0x00D1, 10.7)
    add_tilde("n", "ntilde", 0x00F1, 7.9)
    add_ring("A", "Aring", 0x00C5, 11.1)
    add_ring("a", "aring", 0x00E5, 8.3)

    # C / c cedilla
    out.append(
        compose_glyphs(
            by_name["C"],
            [line(2.5, 0.0, 2.5, -0.7), arc(2.5, -1.5, 0.9, 0.8, -140, 90, stroke_scale=0.85)],
            name="Ccedilla",
            codepoints=(0x00C7,),
        )
    )
    out.append(
        compose_glyphs(
            by_name["c"],
            [line(2.0, 0.0, 2.0, -0.7), arc(2.0, -1.5, 0.9, 0.8, -140, 90, stroke_scale=0.85)],
            name="ccedilla",
            codepoints=(0x00E7,),
        )
    )

    return out
