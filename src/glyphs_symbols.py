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

from .engine import GlyphDef, arc, circle, line, poly
from .glyph_helpers import _s
from .glyphs_gdt import build_gdt
from .glyphs_greek import build_greek
from .glyphs_math_symbols import build_math_symbols
from .metrics import OV


def build_symbol_glyphs(ascii_by_name: dict[str, GlyphDef] | None = None) -> list[GlyphDef]:
    g: list[GlyphDef] = []

    # ------------------------------------------------------------------
    # Diameter & Hole Callout Symbols
    # ------------------------------------------------------------------
    # U+2300 (⌀): ISO 3098-2:2000 / ISO 3098-5 (346) — 7.0d (0.7h) true circle + full-cap ~73-deg slash
    g.append(
        _s(
            "diameter",
            0x2300,
            6.0,
            [
                circle(3.0, 4.5, 3.0),
                line(1.65, 0.0, 4.35, 9.0),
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

    g.extend(build_gdt(ascii_by_name))
    g.extend(build_math_symbols(ascii_by_name))
    g.extend(build_greek())
    return g
