from __future__ import annotations

from .engine import GlyphDef, arc, circle, line, poly, scale_primitives
from .glyph_helpers import _s


def build_gdt(ascii_by_name: dict[str, GlyphDef] | None) -> list[GlyphDef]:
    g: list[GlyphDef] = []

    # ------------------------------------------------------------------
    # GD&T Symbols (ISO 1101 / ASME Y14.5)
    # ------------------------------------------------------------------
    # U+2316 (⌖): Position (circle + crosshair protruding evenly on all 4 sides)
    g.append(
        _s(
            "position",
            0x2316,
            7.6,
            [
                circle(3.8, 4.5, 2.4),
                line(0.0, 4.5, 7.6, 4.5),
                line(3.8, 0.7, 3.8, 8.3),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+25CB (○): Circularity / Roundness
    g.append(_s("circularity", 0x25CB, 6.4, [circle(3.2, 4.5, 3.2)], lsb=0.8, rsb=0.8))
    # U+232D (⌭): Cylindricity (circle cleanly separated between two ~68-deg parallel lines)
    g.append(
        _s(
            "cylindricity",
            0x232D,
            9.6,
            [
                circle(4.8, 4.5, 1.80),
                line(0.0, 1.0, 2.8, 8.0),
                line(6.8, 1.0, 9.6, 8.0),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+23E4 (⏤): Straightness
    g.append(_s("straightness", 0x23E4, 7.0, [line(0.0, 4.5, 7.0, 4.5)], lsb=0.8, rsb=0.8))
    # U+23E5 (⏥): Flatness (parallelogram)
    g.append(
        _s(
            "flatness",
            0x23E5,
            7.6,
            [poly((0.0, 2.0), (5.4, 2.0), (7.6, 7.0), (2.2, 7.0), closed=True)],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+2312 (⌒): Profile of a line (upper semicircle)
    g.append(_s("profileline", 0x2312, 7.0, [arc(3.5, 2.6, 3.5, 3.5, 0, 180)], lsb=0.8, rsb=0.8))
    # U+2313 (⌓): Profile of a surface (closed upper semicircle)
    g.append(
        _s(
            "profilesurface",
            0x2313,
            7.0,
            [arc(3.5, 2.6, 3.5, 3.5, 0, 180), line(0.0, 2.6, 7.0, 2.6)],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+2225 (∥): Parallelism (two 60-deg lines)
    g.append(
        _s(
            "parallel",
            0x2225,
            5.6,
            [line(0.0, 0.6, 3.0, 8.4), line(2.6, 0.6, 5.6, 8.4)],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+22A5 (⊥): Perpendicularity
    g.append(
        _s(
            "perpendicular",
            0x22A5,
            6.4,
            [line(0.0, 0.8, 6.4, 0.8), line(3.2, 0.8, 3.2, 8.4)],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+2220 (∠): Angularity
    g.append(
        _s(
            "angle",
            0x2220,
            6.6,
            [poly((6.6, 7.4), (0.0, 1.4), (6.6, 1.4))],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+2197 (↗): Circular runout
    g.append(
        _s(
            "runout",
            0x2197,
            6.2,
            [
                line(0.0, 1.0, 6.0, 8.2),
                poly((3.4, 7.9), (6.0, 8.2), (5.5, 5.6)),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+2330 (⌰): Total runout (two parallel ↗ arrows joined at bottom, clear spacing at 2.5-3.5mm)
    g.append(
        _s(
            "totalrunout",
            0x2330,
            9.2,
            [
                line(0.0, 1.0, 5.0, 1.0),
                line(0.0, 1.0, 4.2, 8.2),
                poly((1.9, 7.3), (4.2, 8.2), (4.2, 5.7)),
                line(5.0, 1.0, 9.2, 8.2),
                poly((6.9, 7.3), (9.2, 8.2), (9.2, 5.7)),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+25CE (◎): Concentricity / Coaxiality
    g.append(
        _s(
            "concentricity",
            0x25CE,
            6.8,
            [circle(3.4, 4.5, 3.4), circle(3.4, 4.5, 1.6)],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+232F (⌯): Symmetry (three centered horizontal bars)
    g.append(
        _s(
            "symmetry",
            0x232F,
            6.4,
            [
                line(1.2, 7.0, 5.2, 7.0),
                line(0.0, 4.5, 6.4, 4.5),
                line(1.2, 2.0, 5.2, 2.0),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+232E (⌮): All around (circle)
    g.append(_s("allaround", 0x232E, 5.0, [circle(2.5, 4.5, 2.5)], lsb=0.8, rsb=0.8))
    # U+2331 (⌱): Dimension origin (origin circle + right witness line)
    g.append(
        _s(
            "dimensionorigin",
            0x2331,
            6.8,
            [circle(1.4, 4.5, 1.4), line(2.8, 4.5, 6.8, 4.5)],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+2332 (⌲): Conical taper (ISO 3040 taper triangle pointing right)
    g.append(
        _s(
            "conicaltaper",
            0x2332,
            7.2,
            [poly((0.0, 2.0), (7.2, 4.5), (0.0, 7.0), closed=True)],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+2333 (⌳): Slope
    g.append(_s("slope", 0x2333, 6.6, [poly((0.0, 2.0), (6.6, 2.0), (0.0, 6.6))], lsb=0.8, rsb=0.8))
    # U+2194 (↔): Between (ISO 1101 / ASME Y14.5 modifier)
    g.append(
        _s(
            "arrowboth",
            0x2194,
            7.4,
            [
                line(0.0, 4.5, 7.4, 4.5),
                poly((2.1, 6.1), (0.0, 4.5), (2.1, 2.9)),
                poly((5.3, 6.1), (7.4, 4.5), (5.3, 2.9)),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+24BA..U+24CA: ISO 1101 / ASME Y14.5 circled single-letter modifiers (prevents OS Emoji fallback on Ⓜ)
    if ascii_by_name:
        circled_specs = [
            ("circledE", 0x24BA, "E"),
            ("circledF", 0x24BB, "F"),
            ("circledI", 0x24BE, "I"),
            ("circledL", 0x24C1, "L"),
            ("circledM", 0x24C2, "M"),
            ("circledP", 0x24C5, "P"),
            ("circledR", 0x24C7, "R"),
            ("circledS", 0x24C8, "S"),
            ("circledT", 0x24C9, "T"),
            ("circledU", 0x24CA, "U"),
        ]
        mod_r = 4.0
        mod_scale = 0.48
        mod_dy = 4.5 - (9.0 * mod_scale) / 2.0
        for gname, cp, letter in circled_specs:
            base = ascii_by_name[letter]
            dx = mod_r - (base.width_g * mod_scale) / 2.0
            inner = scale_primitives(base.prims, scale=mod_scale, dx=dx, dy=mod_dy, stroke_scale=0.78)
            g.append(_s(gname, cp, mod_r * 2.0, [circle(mod_r, 4.5, mod_r), *inner], lsb=0.8, rsb=0.8))
    # U+25A1 (□): Square (e.g. □20)
    g.append(
        _s(
            "square",
            0x25A1,
            6.0,
            [poly((0.0, 1.5), (6.0, 1.5), (6.0, 7.5), (0.0, 7.5), closed=True)],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+25B3 (△) & U+25BD (▽)
    g.append(_s("triangleup", 0x25B3, 6.4, [poly((0.0, 1.2), (6.4, 1.2), (3.2, 7.6), closed=True)]))
    g.append(_s("triangledown", 0x25BD, 6.4, [poly((0.0, 7.6), (6.4, 7.6), (3.2, 1.2), closed=True)]))
    return g
