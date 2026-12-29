"""Mechanical engineering, GD&T, hole callout, math, and Greek symbols for ISOpen.

Covers:
  - Diameter signs: U+00D8 (Ø), U+00F8 (ø), U+2300 (⌀)
  - Hole callout:   U+2334 (⌴ counterbore), U+2335 (⌵ countersink), U+21A7 (↧ depth)
  - GD&T (ISO 1101): U+2316 (⌖ position), U+2225 (∥), U+22A5 (⊥), U+2220 (∠),
                     U+25CB (○), U+232D (⌭ cylindricity), U+2312 (⌒), U+2313 (⌓),
                     U+23E4 (⏤ straightness), U+23E5 (⏥ flatness), U+2197 (↗),
                     U+2330 (⌰ total runout), U+232F (⌯ symmetry), U+232E (⌮ all around),
                     U+2331 (⌱ dimension origin), U+2332 (⌲ conical taper),
                     U+2333 (⌳ slope), U+2194 (↔ between), U+25A1 (□ square),
                     U+24BA..U+24CA (Ⓔ Ⓕ Ⓘ Ⓛ Ⓜ Ⓟ Ⓡ Ⓢ Ⓣ Ⓤ circled modifiers)
  - Math/tolerance: ± ° × ÷ − – — · ≤ ≥ ≠ ≈ ∞ √ ¹ ² ³ ′ ″ ‰
  - Greek:          Α..Ω, α..ω, µ (U+00B5)
"""

from __future__ import annotations

import math

from .engine import GlyphDef, arc, circle, cubic, dot, ellipse, line, poly, scale_primitives
from .metrics import OV


def _s(
    name: str,
    codepoints: int | tuple[int, ...],
    w: float,
    prims: list,
    *,
    lsb: float = 1.0,
    rsb: float = 1.0,
) -> GlyphDef:
    cps = (codepoints,) if isinstance(codepoints, int) else codepoints
    return GlyphDef(name=name, codepoints=cps, width_g=w, prims=tuple(prims), lsb_g=lsb, rsb_g=rsb)


def build_symbol_glyphs(ascii_by_name: dict[str, GlyphDef] | None = None) -> list[GlyphDef]:
    g: list[GlyphDef] = []

    # ------------------------------------------------------------------
    # Diameter & Hole Callout Symbols
    # ------------------------------------------------------------------
    # U+2300 (⌀): ISO 3098 diameter sign — true circle + 60-deg slash protruding cleanly
    g.append(
        _s(
            "diameter",
            0x2300,
            5.8,
            [
                circle(2.9, 4.5, 2.75),
                line(0.4, 0.2, 5.4, 8.8),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+00D8 (Ø): Latin O with stroke (widely typed as diameter in CAD)
    g.append(
        _s(
            "Oslash",
            0x00D8,
            5.6,
            [
                line(0.3, 2.5, 0.3, 6.5),
                line(5.3, 2.5, 5.3, 6.5),
                arc(2.8, 6.5, 2.5, 2.5 + OV, 0, 180),
                arc(2.8, 2.5, 2.5, 2.5 + OV, 180, 360),
                line(0.0, 0.2, 5.6, 8.8),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+00F8 (ø): lowercase o with stroke
    g.append(
        _s(
            "oslash",
            0x00F8,
            4.6,
            [
                line(0.3, 2.0, 0.3, 4.0),
                line(4.3, 2.0, 4.3, 4.0),
                arc(2.3, 4.0, 2.0, 2.0 + OV, 0, 180),
                arc(2.3, 2.0, 2.0, 2.0 + OV, 180, 360),
                line(0.0, -0.3, 4.6, 6.3),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    # U+2334 (⌴): Counterbore / spotface (ISO 15786: open top box, width ~8d, height ~4.5d)
    g.append(
        _s(
            "counterbore",
            0x2334,
            7.4,
            [
                poly((0.0, 6.2), (0.0, 1.4), (7.4, 1.4), (7.4, 6.2)),
            ],
            lsb=0.9,
            rsb=0.9,
        )
    )
    # U+2335 (⌵): Countersink (ISO 15786: 90-deg V)
    g.append(
        _s(
            "countersink",
            0x2335,
            7.4,
            [
                poly((0.0, 6.2), (3.7, 1.4), (7.4, 6.2)),
            ],
            lsb=0.9,
            rsb=0.9,
        )
    )
    # U+21A7 (↧): Depth symbol (horizontal top bar + downward arrow)
    g.append(
        _s(
            "depth",
            0x21A7,
            5.4,
            [
                line(0.0, 8.8, 5.4, 8.8),
                line(2.7, 8.8, 2.7, 0.0),
                poly((0.8, 3.0), (2.7, 0.0), (4.6, 3.0)),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )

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
    # Superscripts ¹ ² ³ (for mm², mm³, etc.)
    g.append(
        _s(
            "onesuperior",
            0x00B9,
            1.6,
            [poly((0.0, 8.1), (1.4, 9.4), (1.4, 4.6), stroke_scale=0.82)],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _s(
            "twosuperior",
            0x00B2,
            2.6,
            [
                arc(1.3, 8.2, 1.3, 1.2, -25, 165, stroke_scale=0.82),
                poly((2.48, 7.69), (0.0, 4.6), (2.6, 4.6), stroke_scale=0.82),
            ],
            lsb=0.6,
            rsb=0.6,
        )
    )
    g.append(
        _s(
            "threesuperior",
            0x00B3,
            2.6,
            [
                arc(1.3, 8.2, 1.25, 1.2, -90, 155, stroke_scale=0.82),
                line(0.9, 7.0, 1.3, 7.0, stroke_scale=0.82),
                arc(1.3, 5.8, 1.3, 1.2, -155, 90, stroke_scale=0.82),
            ],
            lsb=0.6,
            rsb=0.6,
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
                cubic((0.26, 7.1), (0.6, 5.6), (3.8, 5.1), (4.0, 3.6)),
                arc(2.1, 1.5, 1.9, 1.5, 205, 375),
                cubic((3.84, 2.1), (3.4, 3.6), (0.4, 4.1), (0.2, 5.5)),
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

    # ------------------------------------------------------------------
    # Greek Uppercase & Lowercase (engineering standards: Δ Ω Φ Σ Π Θ Λ α β γ δ θ λ μ π ρ σ τ φ ω)
    # ------------------------------------------------------------------
    g.append(_s("Gamma", 0x0393, 4.4, [poly((0.0, 0.0), (0.0, 9.0), (4.4, 9.0))]))
    g.append(_s("Delta", (0x0394, 0x2206), 5.6, [poly((0.0, 0.0), (2.8, 9.0), (5.6, 0.0), closed=True)]))
    g.append(
        _s(
            "Theta",
            0x0398,
            5.2,
            [
                line(0.0, 2.5, 0.0, 6.5),
                line(5.2, 2.5, 5.2, 6.5),
                arc(2.6, 6.5, 2.6, 2.5 + OV, 0, 180),
                arc(2.6, 2.5, 2.6, 2.5 + OV, 180, 360),
                line(1.2, 4.5, 4.0, 4.5),
            ],
        )
    )
    g.append(_s("Lambda", 0x039B, 5.4, [poly((0.0, 0.0), (2.7, 9.0), (5.4, 0.0))]))
    g.append(
        _s(
            "Pi",
            0x03A0,
            5.2,
            [poly((0.0, 0.0), (0.0, 9.0), (5.2, 9.0), (5.2, 0.0))],
        )
    )
    g.append(
        _s(
            "Sigma",
            (0x03A3, 0x2211),
            5.0,
            [poly((5.0, 9.0), (0.0, 9.0), (3.0, 4.5), (0.0, 0.0), (5.0, 0.0))],
        )
    )
    g.append(
        _s(
            "Phi",
            0x03A6,
            5.8,
            [
                line(2.9, 0.0, 2.9, 9.0),
                ellipse(2.9, 4.5, 2.9, 2.7),
            ],
        )
    )
    g.append(
        _s(
            "Psi",
            0x03A8,
            5.6,
            [
                line(2.8, 0.0, 2.8, 9.0),
                line(0.0, 9.0, 0.0, 5.2),
                arc(2.8, 5.2, 2.8, 2.4, 180, 360),
                line(5.6, 5.2, 5.6, 9.0),
            ],
        )
    )
    g.append(
        _s(
            "Omega",
            (0x03A9, 0x2126),
            6.0,
            [
                line(0.0, 0.0, 1.9, 0.0),
                line(4.1, 0.0, 6.0, 0.0),
                arc(3.0, 5.2, 2.9, 3.8 + OV, -52, 232),
                line(1.22, 2.2, 1.9, 0.0),
                line(4.78, 2.2, 4.1, 0.0),
            ],
        )
    )

    # Lowercase Greek
    g.append(
        _s(
            "alpha",
            0x03B1,
            4.8,
            [
                cubic((4.6, 5.8), (3.4, 1.0), (2.4, -OV), (1.5, -OV)),
                arc(1.5, 3.0, 1.5, 3.0 + OV, 90, 270),
                cubic((1.5, 6.0 + OV), (2.6, 6.0 + OV), (3.4, 4.2), (4.2, 0.5)),
                arc(4.6, 0.6, 0.45, 0.6, 200, 310),
            ],
        )
    )
    g.append(
        _s(
            "beta",
            0x03B2,
            4.4,
            [
                line(0.0, -3.0, 0.0, 7.0),
                arc(2.0, 7.0, 2.0, 2.0 + OV, -60, 180),
                line(1.4, 5.0, 2.2, 5.0),
                arc(2.2, 2.5, 2.2, 2.5 + OV, -160, 90),
            ],
        )
    )
    g.append(
        _s(
            "gamma",
            0x03B3,
            4.2,
            [
                cubic((0.0, 6.0), (1.0, 6.0), (2.2, 2.0), (2.2, -2.0)),
                arc(1.7, -2.0, 0.5, 1.0, 180, 360),
                cubic((1.2, -2.0), (1.2, 0.5), (3.4, 4.0), (4.2, 6.0)),
            ],
        )
    )
    g.append(
        _s(
            "delta",
            0x03B4,
            4.2,
            [
                ellipse(2.1, 2.6, 2.1, 2.6 + OV),
                cubic((2.1, 5.2), (0.6, 6.6), (0.6, 8.6), (2.2, 8.8)),
                line(2.2, 8.8, 3.8, 8.2),
            ],
        )
    )
    g.append(
        _s(
            "epsilon",
            0x03B5,
            3.8,
            [
                arc(2.0, 4.6, 1.8, 1.4 + OV, 25, 270),
                line(1.2, 3.2, 2.8, 3.2),
                arc(2.0, 1.6, 2.0, 1.6 + OV, 90, 335),
            ],
        )
    )
    g.append(
        _s(
            "eta",
            0x03B7,
            4.0,
            [
                line(0.0, 0.0, 0.0, 6.0),
                line(0.0, 6.0, 2.2, 6.0),
                arc(2.2, 4.2, 1.8, 1.8, 0, 90),
                line(4.0, 4.2, 4.0, -3.0),
            ],
        )
    )
    g.append(
        _s(
            "theta",
            0x03B8,
            4.2,
            [
                line(0.0, 2.2, 0.0, 6.8),
                line(4.2, 2.2, 4.2, 6.8),
                arc(2.1, 6.8, 2.1, 2.2 + OV, 0, 180),
                arc(2.1, 2.2, 2.1, 2.2 + OV, 180, 360),
                line(0.0, 4.5, 4.2, 4.5),
            ],
        )
    )
    g.append(
        _s(
            "lambda",
            0x03BB,
            4.6,
            [
                line(0.6, 9.0, 4.6, 0.0),
                line(2.4, 5.0, 0.0, 0.0),
            ],
        )
    )
    # µ (U+00B5 micro) & μ (U+03BC Greek mu)
    g.append(
        _s(
            "mu",
            (0x00B5, 0x03BC),
            4.2,
            [
                line(0.0, 6.0, 0.0, -3.0),
                arc(1.7, 1.6, 1.7, 1.6 + OV, 180, 270),
                line(1.7, -OV, 4.0, -OV),
                line(4.0, 6.0, 4.0, 0.8),
                arc(4.5, 0.8, 0.5, 0.8, 180, 270),
            ],
        )
    )
    g.append(
        _s(
            "pi",
            0x03C0,
            4.8,
            [
                line(0.0, 6.0, 4.8, 6.0),
                line(1.2, 6.0, 1.2, 0.0),
                line(3.6, 6.0, 3.6, 0.8),
                arc(4.3, 0.8, 0.7, 0.8, 180, 270),
            ],
        )
    )
    g.append(
        _s(
            "rho",
            0x03C1,
            4.0,
            [
                line(0.0, 3.2, 0.0, -3.0),
                ellipse(2.0, 3.0, 2.0, 3.0 + OV),
            ],
        )
    )
    g.append(
        _s(
            "sigma",
            0x03C3,
            4.6,
            [
                ellipse(2.0, 3.0, 2.0, 3.0 + OV),
                line(2.0, 6.0, 4.6, 6.0),
            ],
        )
    )
    g.append(
        _s(
            "tau",
            0x03C4,
            4.0,
            [
                line(0.0, 6.0, 4.0, 6.0),
                line(2.0, 6.0, 2.0, 0.9),
                arc(2.9, 0.9, 0.9, 0.9, 180, 270),
            ],
        )
    )
    g.append(
        _s(
            "phi",
            (0x03C6, 0x03D5),
            4.6,
            [
                ellipse(2.3, 3.0, 2.3, 3.0 + OV),
                line(2.3, -3.0, 2.3, 7.6),
            ],
        )
    )
    g.append(
        _s(
            "omega",
            0x03C9,
            5.8,
            [
                line(0.0, 6.0, 0.0, 1.8),
                arc(1.45, 1.8, 1.45, 1.8 + OV, 180, 360),
                line(2.9, 1.8, 2.9, 4.2),
                arc(4.35, 1.8, 1.45, 1.8 + OV, 180, 360),
                line(5.8, 1.8, 5.8, 6.0),
            ],
        )
    )

    # Full-width engineering aliases often typed accidentally or in bilingual specs (not CJK text)
    # Keep clean ASCII/ISO scope; CJK punctuation lives in Extended CJK edition.

    return g
