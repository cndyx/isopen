from __future__ import annotations

from .engine import GlyphDef, arc, arc_pt, cubic, ellipse, line, poly
from .glyph_helpers import _g
from .metrics import DIGIT_ADVANCE, OV


def build_digits() -> list[GlyphDef]:
    g: list[GlyphDef] = []

    # ------------------------------------------------------------------
    # Tabular Digits 0..9 (all advance = DIGIT_ADVANCE = 490 = 7d)
    # ------------------------------------------------------------------
    # 0: official ISO 3098-2 / 3098-5 (201) pure continuous ellipse (distinct from straight-sided 'O')
    g.append(
        _g(
            "zero",
            "0",
            4.0,
            [
                ellipse(2.0, 4.5, 2.0, 4.5),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 1: official ISO 3098-2 / 3098-5 (202) crisp angled flag (1.8x1.8, well above 7d line) + vertical stem
    g.append(
        _g(
            "one",
            "1",
            1.8,
            [
                poly((0.0, 7.2), (1.8, 9.0), (1.8, 0.0)),
            ],
            adv=DIGIT_ADVANCE,
            x_shift=1.1,
        )
    )
    # 2: smooth rounded arch + crisp diagonal + flat base (exact trigonometric join)
    g.append(
        _g(
            "two",
            "2",
            4.0,
            [
                arc(2.0, 7.0, 2.0, 2.0 + OV, -24, 162),
                poly(arc_pt(2.0, 7.0, 2.0, 2.0 + OV, -24), (0.0, 0.0), (4.0, 0.0)),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 3: official ISO 3098-1:2015 Figure 3 — flat top/bottom + straight right wall + quarter-circle corners
    g.append(
        _g(
            "three",
            "3",
            4.0,
            [
                line(0.0, 9.0, 2.0, 9.0),
                arc(2.0, 7.0, 2.0, 2.0, -90, 90),
                line(1.2, 5.0, 2.0, 5.0),
                arc(2.0, 3.0, 2.0, 2.0, 0, 90),
                line(4.0, 3.0, 4.0, 2.0),
                arc(2.0, 2.0, 2.0, 2.0, -90, 0),
                line(2.0, 0.0, 0.0, 0.0),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 4: classic ISO 3098 open-apex triangle + vertical stem
    g.append(
        _g(
            "four",
            "4",
            4.0,
            [
                poly((2.3, 9.0), (0.0, 2.4), (4.0, 2.4)),
                line(3.0, 4.8, 3.0, 0.0),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 5: official ISO 3098-1:2015 Figure 3 — top bar 0.5d shorter than bowl (3.5 vs 4.0)
    g.append(
        _g(
            "five",
            "5",
            4.0,
            [
                poly((3.5, 9.0), (0.0, 9.0), (0.0, 5.2), (2.0, 5.2)),
                arc(2.0, 3.2, 2.0, 2.0, 0, 90),
                line(4.0, 3.2, 4.0, 2.0),
                arc(2.0, 2.0, 2.0, 2.0, -90, 0),
                line(2.0, 0.0, 0.0, 0.0),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 6: official ISO 3098-2 — sweeping arch into flat-top stadium lower bowl
    g.append(
        _g(
            "six",
            "6",
            4.0,
            [
                cubic((3.0, 9.0), (1.0, 8.6), (0.0, 6.8), (0.0, 5.0)),
                line(0.0, 5.0, 0.0, 2.0),
                arc(2.0, 2.0, 2.0, 2.0, 180, 360),
                line(4.0, 2.0, 4.0, 3.0),
                arc(2.0, 3.0, 2.0, 2.0, 0, 90),
                line(2.0, 5.0, 0.0, 5.0),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 7: clean ISO 3098 top bar + sweeping diagonal (no crossbar)
    g.append(
        _g(
            "seven",
            "7",
            4.0,
            [
                poly((0.0, 9.0), (4.0, 9.0), (1.3, 0.0)),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 8: official ISO 3098-2 — upper round loop over lower stadium loop, tangent at y=5.0
    g.append(
        _g(
            "eight",
            "8",
            4.0,
            [
                ellipse(2.0, 7.0, 1.85, 2.0),
                arc(2.0, 3.0, 2.0, 2.0, 0, 180),
                line(0.0, 3.0, 0.0, 2.0),
                line(4.0, 3.0, 4.0, 2.0),
                arc(2.0, 2.0, 2.0, 2.0, 180, 360),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 9: exact 180-deg rotation of ISO 3098-2 '6'
    g.append(
        _g(
            "nine",
            "9",
            4.0,
            [
                cubic((1.0, 0.0), (3.0, 0.4), (4.0, 2.2), (4.0, 4.0)),
                line(4.0, 4.0, 4.0, 7.0),
                arc(2.0, 7.0, 2.0, 2.0, 0, 180),
                line(0.0, 7.0, 0.0, 6.0),
                arc(2.0, 6.0, 2.0, 2.0, 180, 270),
                line(2.0, 4.0, 4.0, 4.0),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    return g
