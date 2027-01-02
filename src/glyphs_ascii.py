"""ISO 3098 Type B parametric skeletons for all 95 printable ASCII characters (U+0020..U+007E).

Grid conventions:
  - Baseline centerline gy = 0.0 (outer bottom = 0)
  - x-height top centerline gy = 6.0 (outer top = 490 = 0.7h)
  - Cap top centerline gy = 9.0 (outer top = 700 = 1.0h)
  - Descender bottom centerline gy = -3.0 (outer bottom = -210 = -0.3h)
  - Digits 0..9 share exact tabular advance width DIGIT_ADVANCE = 490 (7d).
"""

from __future__ import annotations

from .engine import GlyphDef, line, poly
from .glyphs_digits import build_digits
from .glyphs_lowercase import build_lowercase
from .glyphs_punctuation import build_punctuation
from .glyphs_uppercase import build_uppercase
from .metrics import SPACE_ADVANCE, D


def build_ascii_glyphs() -> list[GlyphDef]:
    g: list[GlyphDef] = []

    # ------------------------------------------------------------------
    # .notdef and Space
    # ------------------------------------------------------------------
    g.append(
        GlyphDef(
            name=".notdef",
            codepoints=(),
            width_g=4.0,
            prims=(
                poly((0, 0), (4, 0), (4, 9), (0, 9), closed=True),
                line(0, 0, 4, 9),
                line(0, 9, 4, 0),
            ),
        )
    )
    g.append(
        GlyphDef(
            name="space",
            codepoints=(0x0020, 0x00A0),
            width_g=0.0,
            prims=(),
            advance_override=round(SPACE_ADVANCE * D),
        )
    )

    g.extend(build_digits())
    g.extend(build_uppercase())
    g.extend(build_lowercase())
    g.extend(build_punctuation())
    return g
