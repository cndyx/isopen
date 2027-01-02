from __future__ import annotations

from .engine import (
    GlyphDef,
    arc,
    arc_pt,
    circle,
    cubic,
    dot,
    line,
    poly,
    scale_primitives,
)
from .glyph_helpers import _s


def build_math_symbols(ascii_by_name: dict[str, GlyphDef] | None) -> list[GlyphDef]:
    g: list[GlyphDef] = []

    # ------------------------------------------------------------------
    # Math, Tolerance & Dimension Punctuation
    # ------------------------------------------------------------------
    g.append(
        _s(
            "plusminus",
            0x00B1,
            4.4,
            [
                line(0.0, 5.6, 4.4, 5.6),
                line(2.2, 3.4, 2.2, 7.8),
                line(0.0, 1.4, 4.4, 1.4),
            ],
        )
    )
    g.append(_s("degree", 0x00B0, 2.4, [circle(1.2, 7.8, 1.2)], lsb=0.6, rsb=0.7))
    g.append(
        _s(
            "multiply",
            0x00D7,
            4.2,
            [line(0.0, 2.4, 4.2, 6.6), line(0.0, 6.6, 4.2, 2.4)],
            lsb=0.9,
            rsb=0.9,
        )
    )
    g.append(
        _s(
            "divide",
            0x00F7,
            4.4,
            [
                line(0.0, 4.5, 4.4, 4.5),
                dot(2.2, 7.0, radius_scale=0.60),
                dot(2.2, 2.0, radius_scale=0.60),
            ],
        )
    )
    g.append(_s("minus", 0x2212, 4.4, [line(0.0, 4.5, 4.4, 4.5)]))
    g.append(_s("endash", 0x2013, 5.0, [line(0.0, 4.5, 5.0, 4.5)], lsb=0.8, rsb=0.8))
    g.append(_s("emdash", 0x2014, 7.6, [line(0.0, 4.5, 7.6, 4.5)], lsb=0.7, rsb=0.7))
    g.append(_s("periodcentered", (0x00B7, 0x22C5), 0.0, [dot(0.0, 4.5, radius_scale=0.62)], lsb=1.1, rsb=1.1))
    g.append(
        _s(
            "lessequal",
            0x2264,
            4.4,
            [poly((4.4, 7.6), (0.0, 5.4), (4.4, 3.2)), line(0.0, 1.4, 4.4, 1.4)],
        )
    )
    g.append(
        _s(
            "greaterequal",
            0x2265,
            4.4,
            [poly((0.0, 7.6), (4.4, 5.4), (0.0, 3.2)), line(0.0, 1.4, 4.4, 1.4)],
        )
    )
    g.append(
        _s(
            "notequal",
            0x2260,
            4.4,
            [
                line(0.0, 5.7, 4.4, 5.7),
                line(0.0, 3.3, 4.4, 3.3),
                line(0.9, 1.4, 3.5, 7.6),
            ],
        )
    )
    g.append(
        _s(
            "approxequal",
            0x2248,
            4.8,
            [
                cubic((0.0, 5.4), (1.0, 7.1), (1.8, 6.9), (2.4, 5.6)),
                cubic((2.4, 5.6), (3.0, 4.3), (3.8, 4.1), (4.8, 5.8)),
                cubic((0.0, 3.0), (1.0, 4.7), (1.8, 4.5), (2.4, 3.2)),
                cubic((2.4, 3.2), (3.0, 1.9), (3.8, 1.7), (4.8, 3.4)),
            ],
        )
    )
    g.append(
        _s(
            "infinity",
            0x221E,
            6.8,
            [
                cubic((3.4, 4.5), (2.2, 6.6), (0.0, 6.6), (0.0, 4.5)),
                cubic((0.0, 4.5), (0.0, 2.4), (2.2, 2.4), (3.4, 4.5)),
                cubic((3.4, 4.5), (4.6, 6.6), (6.8, 6.6), (6.8, 4.5)),
                cubic((6.8, 4.5), (6.8, 2.4), (4.6, 2.4), (3.4, 4.5)),
            ],
        )
    )
    g.append(
        _s(
            "radical",
            0x221A,
            5.4,
            [poly((0.0, 4.2), (1.4, 0.0), (3.6, 9.0), (5.4, 9.0))],
        )
    )
    # Superscripts ¹ ² ³ (for mm², mm³, etc.) — scaled directly from ISO 3098 digits 1, 2, 3
    if ascii_by_name:
        sup_scale = 0.54
        sup_dy = 4.6
        for gname, cp, digit_name in (
            ("onesuperior", 0x00B9, "one"),
            ("twosuperior", 0x00B2, "two"),
            ("threesuperior", 0x00B3, "three"),
        ):
            base = ascii_by_name[digit_name]
            prims = scale_primitives(base.prims, scale=sup_scale, dx=0.0, dy=sup_dy, stroke_scale=0.80)
            g.append(
                _s(
                    gname,
                    cp,
                    round(base.width_g * sup_scale, 3),
                    prims,
                    lsb=0.65,
                    rsb=0.65,
                )
            )
    # Primes (arcminute ′ and arcsecond ″)
    g.append(_s("prime", 0x2032, 0.8, [line(0.0, 6.4, 0.8, 9.2)], lsb=0.6, rsb=0.7))
    g.append(
        _s(
            "second",
            0x2033,
            2.4,
            [line(0.0, 6.4, 0.8, 9.2), line(1.6, 6.4, 2.4, 9.2)],
            lsb=0.6,
            rsb=0.7,
        )
    )
    g.append(
        _s(
            "perthousand",
            0x2030,
            9.2,
            [
                line(0.8, 0.0, 5.2, 9.0),
                circle(1.1, 7.4, 1.05),
                circle(4.7, 1.6, 1.05),
                circle(8.1, 1.6, 1.05),
            ],
        )
    )
    g.append(
        _s(
            "section",
            0x00A7,
            4.2,
            [
                arc(2.1, 7.5, 1.9, 1.5, 25, 195),
                cubic(arc_pt(2.1, 7.5, 1.9, 1.5, 195), (0.6, 5.6), (3.8, 5.1), (4.0, 3.6)),
                arc(2.1, 1.5, 1.9, 1.5, 205, 375),
                cubic(arc_pt(2.1, 1.5, 1.9, 1.5, 375), (3.4, 3.6), (0.4, 4.1), (0.2, 5.5)),
            ],
        )
    )
    g.append(
        _s(
            "copyright",
            0x00A9,
            7.0,
            [
                circle(3.5, 4.5, 3.5),
                arc(3.6, 4.5, 1.7, 1.8, 40, 320, stroke_scale=0.85),
            ],
        )
    )
    g.append(
        _s(
            "registered",
            0x00AE,
            7.0,
            [
                circle(3.5, 4.5, 3.5),
                poly((2.3, 2.5), (2.3, 6.5), (3.7, 6.5), stroke_scale=0.82),
                arc(3.7, 5.5, 1.0, 1.0, -90, 90, stroke_scale=0.82),
                line(2.3, 4.5, 3.7, 4.5, stroke_scale=0.82),
                line(3.7, 4.5, 4.8, 2.5, stroke_scale=0.82),
            ],
        )
    )
    return g
