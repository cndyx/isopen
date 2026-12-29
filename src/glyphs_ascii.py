"""ISO 3098 Type B parametric skeletons for all 95 printable ASCII characters (U+0020..U+007E).

Grid conventions:
  - Baseline centerline gy = 0.0 (outer bottom = 0)
  - x-height top centerline gy = 6.0 (outer top = 490 = 0.7h)
  - Cap top centerline gy = 9.0 (outer top = 700 = 1.0h)
  - Descender bottom centerline gy = -3.0 (outer bottom = -210 = -0.3h)
  - Digits 0..9 share exact tabular advance width DIGIT_ADVANCE = 490 (7d).
"""

from __future__ import annotations

from .engine import GlyphDef, arc, circle, cubic, dot, ellipse, line, poly
from .metrics import D, DIGIT_ADVANCE, OV, SPACE_ADVANCE


def _g(
    name: str,
    ch: str | int,
    w: float,
    prims: list,
    *,
    lsb: float = 1.0,
    rsb: float = 1.0,
    adv: int | None = None,
    x_shift: float = 0.0,
) -> GlyphDef:
    cp = ord(ch) if isinstance(ch, str) else ch
    return GlyphDef(
        name=name,
        codepoints=(cp,),
        width_g=w,
        prims=tuple(prims),
        lsb_g=lsb,
        rsb_g=rsb,
        advance_override=adv,
        x_shift_g=x_shift,
    )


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
            advance_override=int(round(SPACE_ADVANCE * D)),
        )
    )

    # ------------------------------------------------------------------
    # Tabular Digits 0..9 (all advance = DIGIT_ADVANCE = 490 = 7d)
    # ------------------------------------------------------------------
    # 0: classic ISO 3098 stadium (straight sides + top/bottom semicircles)
    g.append(
        _g(
            "zero",
            "0",
            4.0,
            [
                line(0, 2.0, 0, 7.0),
                line(4, 2.0, 4, 7.0),
                arc(2.0, 7.0, 2.0, 2.0 + OV, 0, 180),
                arc(2.0, 2.0, 2.0, 2.0 + OV, 180, 360),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 1: clean ISO 3098 angled flag + vertical stem, centered in tabular cell
    g.append(
        _g(
            "one",
            "1",
            2.2,
            [
                poly((0.0, 6.8), (2.2, 9.0), (2.2, 0.0)),
            ],
            adv=DIGIT_ADVANCE,
            x_shift=0.9,
        )
    )
    # 2: smooth rounded arch + crisp diagonal + flat base
    g.append(
        _g(
            "two",
            "2",
            4.0,
            [
                arc(2.0, 7.0, 2.0, 2.0 + OV, -24, 162),
                poly((3.827, 6.186), (0.0, 0.0), (4.0, 0.0)),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 3: classic ISO 3098 rounded upper + lower bowls
    g.append(
        _g(
            "three",
            "3",
            4.0,
            [
                line(0.2, 9.0, 2.1, 9.0),
                arc(2.1, 7.0, 1.8, 2.0, -90, 90),
                line(1.4, 5.0, 2.0, 5.0),
                arc(2.0, 2.5, 2.0, 2.5 + OV, -90, 90),
                line(0.0, -OV, 2.0, -OV),
                arc(2.0, 2.5, 2.0, 2.5 + OV, 180, 270),  # soft left curl replaced below
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # Replace 'three' cleanly without stray quarter-arc:
    g.pop()
    g.append(
        _g(
            "three",
            "3",
            4.0,
            [
                arc(2.0, 7.0, 1.9, 2.0 + OV, -90, 155),
                line(1.5, 5.0, 2.0, 5.0),
                arc(2.0, 2.5, 2.0, 2.5 + OV, -155, 90),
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
    # 5: crisp top bar, short left stem, smooth lower bowl
    g.append(
        _g(
            "five",
            "5",
            4.0,
            [
                poly((3.8, 9.0), (0.2, 9.0), (0.2, 5.2), (2.0, 5.2)),
                arc(2.0, 2.6, 2.0, 2.6 + OV, -150, 90),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 6: sweeping top curve into full round lower bowl
    g.append(
        _g(
            "six",
            "6",
            4.0,
            [
                cubic((3.3, 9.0), (1.0, 8.6), (0.0, 6.4), (0.0, 3.0)),
                line(0.0, 3.0, 0.0, 2.1),
                arc(2.0, 2.1, 2.0, 2.1 + OV, 180, 360),
                line(4.0, 2.1, 4.0, 3.1),
                arc(2.0, 3.1, 2.0, 2.1, 0, 180),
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
    # 8: slightly narrower upper oval over fuller lower oval
    g.append(
        _g(
            "eight",
            "8",
            4.0,
            [
                ellipse(2.0, 7.0, 1.75, 2.0 + OV),
                ellipse(2.0, 2.5, 2.0, 2.5 + OV),
            ],
            adv=DIGIT_ADVANCE,
        )
    )
    # 9: exact 180-deg rotation of 6
    g.append(
        _g(
            "nine",
            "9",
            4.0,
            [
                cubic((0.7, 0.0), (3.0, 0.4), (4.0, 2.6), (4.0, 6.0)),
                line(4.0, 6.0, 4.0, 6.9),
                arc(2.0, 6.9, 2.0, 2.1 + OV, 0, 180),
                line(0.0, 6.9, 0.0, 5.9),
                arc(2.0, 5.9, 2.0, 2.1, 180, 360),
            ],
            adv=DIGIT_ADVANCE,
        )
    )

    # ------------------------------------------------------------------
    # Uppercase A..Z (cap gy = 0..9, typical width_g = 5.0 -> outer 6d)
    # ------------------------------------------------------------------
    g.append(
        _g(
            "A",
            "A",
            5.6,
            [
                poly((0.0, 0.0), (2.8, 9.0), (5.6, 0.0)),
                line(0.85, 2.7, 4.75, 2.7),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "B",
            "B",
            5.0,
            [
                poly((0.0, 0.0), (0.0, 9.0), (2.6, 9.0)),
                arc(2.6, 7.0, 2.0, 2.0, -90, 90),
                line(0.0, 5.0, 2.6, 5.0),
                arc(2.6, 2.5, 2.4, 2.5, -90, 90),
                line(0.0, 0.0, 2.6, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "C",
            "C",
            5.0,
            [
                arc(2.6, 6.5, 2.6, 2.5 + OV, 25, 180),
                line(0.0, 2.5, 0.0, 6.5),
                arc(2.6, 2.5, 2.6, 2.5 + OV, 180, 335),
            ],
        )
    )
    g.append(
        _g(
            "D",
            "D",
            5.0,
            [
                poly((0.0, 0.0), (0.0, 9.0), (2.3, 9.0)),
                arc(2.3, 6.3, 2.7, 2.7, 0, 90),
                line(5.0, 2.7, 5.0, 6.3),
                arc(2.3, 2.7, 2.7, 2.7, 270, 360),
                line(0.0, 0.0, 2.3, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "E",
            "E",
            4.6,
            [
                poly((4.6, 9.0), (0.0, 9.0), (0.0, 0.0), (4.6, 0.0)),
                line(0.0, 4.7, 3.8, 4.7),
            ],
        )
    )
    g.append(
        _g(
            "F",
            "F",
            4.5,
            [
                poly((4.5, 9.0), (0.0, 9.0), (0.0, 0.0)),
                line(0.0, 4.7, 3.6, 4.7),
            ],
            rsb=0.8,
        )
    )
    g.append(
        _g(
            "G",
            "G",
            5.0,
            [
                arc(2.5, 6.5, 2.5, 2.5 + OV, 25, 180),
                line(0.0, 2.5, 0.0, 6.5),
                arc(2.5, 2.5, 2.5, 2.5 + OV, 180, 360),
                poly((5.0, 2.5), (5.0, 4.4), (2.8, 4.4)),
            ],
        )
    )
    g.append(
        _g(
            "H",
            "H",
            5.0,
            [
                line(0.0, 0.0, 0.0, 9.0),
                line(5.0, 0.0, 5.0, 9.0),
                line(0.0, 4.7, 5.0, 4.7),
            ],
        )
    )
    g.append(
        _g(
            "I",
            "I",
            0.0,
            [
                line(0.0, 0.0, 0.0, 9.0),
            ],
            lsb=1.1,
            rsb=1.1,
        )
    )
    g.append(
        _g(
            "J",
            "J",
            3.8,
            [
                line(3.8, 9.0, 3.8, 2.2),
                arc(1.9, 2.2, 1.9, 2.2 + OV, 195, 360),
            ],
            lsb=0.8,
        )
    )
    g.append(
        _g(
            "K",
            "K",
            5.0,
            [
                line(0.0, 0.0, 0.0, 9.0),
                line(0.0, 3.6, 5.0, 9.0),
                line(1.85, 5.6, 5.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "L",
            "L",
            4.4,
            [
                poly((0.0, 9.0), (0.0, 0.0), (4.4, 0.0)),
            ],
            rsb=0.8,
        )
    )
    g.append(
        _g(
            "M",
            "M",
            6.4,
            [
                poly((0.0, 0.0), (0.0, 9.0), (3.2, 2.4), (6.4, 9.0), (6.4, 0.0)),
            ],
        )
    )
    g.append(
        _g(
            "N",
            "N",
            5.0,
            [
                poly((0.0, 0.0), (0.0, 9.0), (5.0, 0.0), (5.0, 9.0)),
            ],
        )
    )
    g.append(
        _g(
            "O",
            "O",
            5.0,
            [
                line(0.0, 2.5, 0.0, 6.5),
                line(5.0, 2.5, 5.0, 6.5),
                arc(2.5, 6.5, 2.5, 2.5 + OV, 0, 180),
                arc(2.5, 2.5, 2.5, 2.5 + OV, 180, 360),
            ],
        )
    )
    g.append(
        _g(
            "P",
            "P",
            4.8,
            [
                poly((0.0, 0.0), (0.0, 9.0), (2.6, 9.0)),
                arc(2.6, 6.8, 2.2, 2.2, -90, 90),
                line(0.0, 4.6, 2.6, 4.6),
            ],
        )
    )
    g.append(
        _g(
            "Q",
            "Q",
            5.0,
            [
                line(0.0, 2.5, 0.0, 6.5),
                line(5.0, 2.5, 5.0, 6.5),
                arc(2.5, 6.5, 2.5, 2.5 + OV, 0, 180),
                arc(2.5, 2.5, 2.5, 2.5 + OV, 180, 360),
                line(3.1, 2.2, 5.2, -0.4),
            ],
            rsb=1.1,
        )
    )
    g.append(
        _g(
            "R",
            "R",
            5.0,
            [
                poly((0.0, 0.0), (0.0, 9.0), (2.6, 9.0)),
                arc(2.6, 6.8, 2.2, 2.2, -90, 90),
                line(0.0, 4.6, 2.6, 4.6),
                line(2.8, 4.6, 5.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "S",
            "S",
            5.0,
            [
                arc(2.5, 6.8, 2.35, 2.2 + OV, 22, 180),
                cubic((0.15, 6.8), (0.15, 5.0), (2.0, 4.85), (2.5, 4.65)),
                cubic((2.5, 4.65), (3.1, 4.45), (5.0, 4.2), (5.0, 2.3)),
                arc(2.5, 2.3, 2.5, 2.3 + OV, 200, 360),
            ],
        )
    )
    g.append(
        _g(
            "T",
            "T",
            5.0,
            [
                line(0.0, 9.0, 5.0, 9.0),
                line(2.5, 0.0, 2.5, 9.0),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "U",
            "U",
            5.0,
            [
                line(0.0, 9.0, 0.0, 2.5),
                arc(2.5, 2.5, 2.5, 2.5 + OV, 180, 360),
                line(5.0, 2.5, 5.0, 9.0),
            ],
        )
    )
    g.append(
        _g(
            "V",
            "V",
            5.4,
            [
                poly((0.0, 9.0), (2.7, 0.0), (5.4, 9.0)),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "W",
            "W",
            7.4,
            [
                poly((0.0, 9.0), (1.7, 0.0), (3.7, 6.0), (5.7, 0.0), (7.4, 9.0)),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "X",
            "X",
            5.0,
            [
                line(0.0, 0.0, 5.0, 9.0),
                line(0.0, 9.0, 5.0, 0.0),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    g.append(
        _g(
            "Y",
            "Y",
            5.0,
            [
                poly((0.0, 9.0), (2.5, 4.4), (5.0, 9.0)),
                line(2.5, 4.4, 2.5, 0.0),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "Z",
            "Z",
            4.8,
            [
                poly((0.0, 9.0), (4.8, 9.0), (0.0, 0.0), (4.8, 0.0)),
            ],
        )
    )

    # ------------------------------------------------------------------
    # Lowercase a..z (x-height gy = 0..6, ascenders to 9, descenders to -3)
    # ------------------------------------------------------------------
    g.append(
        _g(
            "a",
            "a",
            4.0,
            [
                arc(2.0, 4.5, 2.0, 1.5 + OV, 0, 150),
                line(4.0, 4.5, 4.0, 0.0),
                line(4.0, 3.2, 1.6, 3.2),
                arc(1.6, 1.6, 1.6, 1.6 + OV, 90, 270),
                line(1.6, -OV, 4.0, -OV),
            ],
        )
    )
    g.append(
        _g(
            "b",
            "b",
            4.0,
            [
                line(0.0, 9.0, 0.0, 0.0),
                line(0.0, 6.0, 2.0, 6.0),
                arc(2.0, 4.0, 2.0, 2.0, 0, 90),
                line(4.0, 2.0, 4.0, 4.0),
                arc(2.0, 2.0, 2.0, 2.0, 270, 360),
                line(0.0, 0.0, 2.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "c",
            "c",
            3.8,
            [
                arc(2.0, 4.0, 2.0, 2.0 + OV, 28, 180),
                line(0.0, 2.0, 0.0, 4.0),
                arc(2.0, 2.0, 2.0, 2.0 + OV, 180, 332),
            ],
        )
    )
    g.append(
        _g(
            "d",
            "d",
            4.0,
            [
                line(4.0, 9.0, 4.0, 0.0),
                line(4.0, 6.0, 2.0, 6.0),
                arc(2.0, 4.0, 2.0, 2.0, 90, 180),
                line(0.0, 2.0, 0.0, 4.0),
                arc(2.0, 2.0, 2.0, 2.0, 180, 270),
                line(2.0, 0.0, 4.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "e",
            "e",
            4.0,
            [
                line(0.0, 3.2, 4.0, 3.2),
                line(4.0, 3.2, 4.0, 4.0),
                arc(2.0, 4.0, 2.0, 2.0 + OV, 0, 180),
                line(0.0, 2.0, 0.0, 4.0),
                arc(2.0, 2.0, 2.0, 2.0 + OV, 180, 325),
            ],
        )
    )
    g.append(
        _g(
            "f",
            "f",
            2.8,
            [
                line(1.2, 0.0, 1.2, 7.6),
                arc(2.6, 7.6, 1.4, 1.4, 90, 180),
                line(2.6, 9.0, 3.0, 9.0),
                line(0.0, 6.0, 2.7, 6.0),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "g",
            "g",
            4.0,
            [
                line(4.0, 6.0, 4.0, -1.0),
                arc(2.0, -1.0, 2.0, 2.0, 200, 360),
                line(4.0, 6.0, 2.0, 6.0),
                arc(2.0, 4.0, 2.0, 2.0, 90, 180),
                line(0.0, 2.0, 0.0, 4.0),
                arc(2.0, 2.0, 2.0, 2.0, 180, 270),
                line(2.0, 0.0, 4.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "h",
            "h",
            4.0,
            [
                line(0.0, 9.0, 0.0, 0.0),
                line(0.0, 6.0, 2.2, 6.0),
                arc(2.2, 4.2, 1.8, 1.8, 0, 90),
                line(4.0, 4.2, 4.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "i",
            "i",
            0.0,
            [
                line(0.0, 0.0, 0.0, 6.0),
                dot(0.0, 8.6, radius_scale=0.58),
            ],
            lsb=1.1,
            rsb=1.1,
        )
    )
    g.append(
        _g(
            "j",
            "j",
            1.6,
            [
                line(1.6, 6.0, 1.6, -1.4),
                arc(0.0, -1.4, 1.6, 1.6, 260, 360),
                dot(1.6, 8.6, radius_scale=0.58),
            ],
            lsb=0.7,
            rsb=1.1,
        )
    )
    g.append(
        _g(
            "k",
            "k",
            3.8,
            [
                line(0.0, 9.0, 0.0, 0.0),
                line(0.0, 2.2, 3.6, 6.0),
                line(1.5, 3.8, 3.8, 0.0),
            ],
        )
    )
    # l: subtle bottom curl so lowercase 'l' is never confused with 'I' or '1'
    g.append(
        _g(
            "l",
            "l",
            1.3,
            [
                line(0.0, 9.0, 0.0, 1.3),
                arc(1.3, 1.3, 1.3, 1.3, 180, 270),
            ],
            lsb=1.0,
            rsb=0.8,
        )
    )
    g.append(
        _g(
            "m",
            "m",
            6.2,
            [
                line(0.0, 0.0, 0.0, 6.0),
                line(0.0, 6.0, 1.7, 6.0),
                arc(1.7, 4.6, 1.4, 1.4, 0, 90),
                line(3.1, 4.6, 3.1, 0.0),
                line(3.1, 6.0, 4.8, 6.0),
                arc(4.8, 4.6, 1.4, 1.4, 0, 90),
                line(6.2, 4.6, 6.2, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "n",
            "n",
            4.0,
            [
                line(0.0, 0.0, 0.0, 6.0),
                line(0.0, 6.0, 2.2, 6.0),
                arc(2.2, 4.2, 1.8, 1.8, 0, 90),
                line(4.0, 4.2, 4.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "o",
            "o",
            4.0,
            [
                line(0.0, 2.0, 0.0, 4.0),
                line(4.0, 2.0, 4.0, 4.0),
                arc(2.0, 4.0, 2.0, 2.0 + OV, 0, 180),
                arc(2.0, 2.0, 2.0, 2.0 + OV, 180, 360),
            ],
        )
    )
    g.append(
        _g(
            "p",
            "p",
            4.0,
            [
                line(0.0, 6.0, 0.0, -3.0),
                line(0.0, 6.0, 2.0, 6.0),
                arc(2.0, 4.0, 2.0, 2.0, 0, 90),
                line(4.0, 2.0, 4.0, 4.0),
                arc(2.0, 2.0, 2.0, 2.0, 270, 360),
                line(0.0, 0.0, 2.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "q",
            "q",
            4.0,
            [
                line(4.0, 6.0, 4.0, -3.0),
                line(4.0, 6.0, 2.0, 6.0),
                arc(2.0, 4.0, 2.0, 2.0, 90, 180),
                line(0.0, 2.0, 0.0, 4.0),
                arc(2.0, 2.0, 2.0, 2.0, 180, 270),
                line(2.0, 0.0, 4.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "r",
            "r",
            2.6,
            [
                line(0.0, 0.0, 0.0, 6.0),
                arc(1.7, 4.3, 1.7, 1.7, 90, 180),
                line(1.7, 6.0, 2.6, 6.0),
            ],
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "s",
            "s",
            3.8,
            [
                arc(1.9, 4.6, 1.75, 1.4 + OV, 20, 180),
                cubic((0.15, 4.6), (0.15, 3.35), (1.5, 3.25), (1.9, 3.1)),
                cubic((1.9, 3.1), (2.4, 2.95), (3.8, 2.8), (3.8, 1.55)),
                arc(1.9, 1.55, 1.9, 1.55 + OV, 200, 360),
            ],
        )
    )
    g.append(
        _g(
            "t",
            "t",
            2.8,
            [
                line(1.2, 8.2, 1.2, 1.3),
                arc(2.5, 1.3, 1.3, 1.3, 180, 270),
                line(2.5, 0.0, 2.8, 0.0),
                line(0.0, 6.0, 2.7, 6.0),
            ],
            lsb=0.7,
            rsb=0.8,
        )
    )
    g.append(
        _g(
            "u",
            "u",
            4.0,
            [
                line(0.0, 6.0, 0.0, 1.8),
                arc(1.8, 1.8, 1.8, 1.8, 180, 270),
                line(1.8, 0.0, 4.0, 0.0),
                line(4.0, 6.0, 4.0, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "v",
            "v",
            4.0,
            [
                poly((0.0, 6.0), (2.0, 0.0), (4.0, 6.0)),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "w",
            "w",
            6.0,
            [
                poly((0.0, 6.0), (1.4, 0.0), (3.0, 4.4), (4.6, 0.0), (6.0, 6.0)),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "x",
            "x",
            4.0,
            [
                line(0.0, 0.0, 4.0, 6.0),
                line(0.0, 6.0, 4.0, 0.0),
            ],
            lsb=0.8,
            rsb=0.8,
        )
    )
    g.append(
        _g(
            "y",
            "y",
            4.0,
            [
                poly((0.0, 6.0), (1.93, 0.0)),
                line(4.0, 6.0, 1.2, -2.1),
                arc(0.3, -2.0, 0.95, 1.0, 250, 345),
            ],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "z",
            "z",
            3.8,
            [
                poly((0.0, 6.0), (3.8, 6.0), (0.0, 0.0), (3.8, 0.0)),
            ],
        )
    )

    # ------------------------------------------------------------------
    # ASCII Punctuation & Operators
    # ------------------------------------------------------------------
    g.append(
        _g(
            "exclam",
            "!",
            0.0,
            [line(0.0, 2.6, 0.0, 9.0), dot(0.0, 0.1, radius_scale=0.62)],
            lsb=1.1,
            rsb=1.1,
        )
    )
    g.append(
        _g(
            "quotedbl",
            '"',
            2.0,
            [line(0.0, 6.6, 0.0, 9.0), line(2.0, 6.6, 2.0, 9.0)],
            lsb=0.9,
            rsb=0.9,
        )
    )
    g.append(
        _g(
            "numbersign",
            "#",
            5.0,
            [
                line(1.2, 0.8, 2.2, 8.2),
                line(3.2, 0.8, 4.2, 8.2),
                line(0.2, 6.0, 5.0, 6.0),
                line(0.0, 3.0, 4.8, 3.0),
            ],
        )
    )
    g.append(
        _g(
            "dollar",
            "$",
            4.8,
            [
                arc(2.4, 6.4, 2.2, 1.9, 20, 180),
                cubic((0.2, 6.4), (0.2, 4.8), (1.9, 4.7), (2.4, 4.5)),
                cubic((2.4, 4.5), (2.9, 4.3), (4.8, 4.1), (4.8, 2.5)),
                arc(2.4, 2.5, 2.4, 1.9, 200, 360),
                line(2.4, -0.7, 2.4, 9.5),
            ],
        )
    )
    g.append(
        _g(
            "percent",
            "%",
            6.2,
            [
                line(0.8, 0.0, 5.4, 9.0),
                circle(1.2, 7.4, 1.2),
                circle(5.0, 1.6, 1.2),
            ],
        )
    )
    g.append(
        _g(
            "ampersand",
            "&",
            5.2,
            [
                # Smooth figure-8: lower-right foot up-left through waist, around top loop,
                # back down-left into lower round bowl, sweeping up-right to cross leg.
                line(5.2, 0.0, 1.1, 5.7),
                cubic((1.1, 5.7), (0.7, 6.3), (0.7, 7.2), (0.7, 7.2)),
                arc(2.15, 7.2, 1.45, 1.8 + OV, 0, 180),
                cubic((3.6, 7.2), (3.6, 5.9), (2.6, 5.2), (1.6, 4.6)),
                cubic((1.6, 4.6), (0.3, 3.8), (0.0, 3.0), (0.0, 2.1)),
                arc(2.15, 2.1, 2.15, 2.1 + OV, 180, 340),
                line(4.17, 1.38, 5.2, 3.6),
            ],
        )
    )
    g.append(
        _g(
            "quotesingle",
            "'",
            0.0,
            [line(0.0, 6.6, 0.0, 9.0)],
            lsb=1.0,
            rsb=1.0,
        )
    )
    g.append(
        _g(
            "parenleft",
            "(",
            2.0,
            [
                cubic((2.0, 9.5), (0.0, 7.2), (0.0, 1.4), (2.0, -0.9)),
            ],
            lsb=0.9,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "parenright",
            ")",
            2.0,
            [
                cubic((0.0, 9.5), (2.0, 7.2), (2.0, 1.4), (0.0, -0.9)),
            ],
            lsb=0.7,
            rsb=0.9,
        )
    )
    g.append(
        _g(
            "asterisk",
            "*",
            3.6,
            [
                line(1.8, 4.5, 1.8, 8.5),
                line(0.07, 5.5, 3.53, 7.5),
                line(0.07, 7.5, 3.53, 5.5),
            ],
        )
    )
    g.append(
        _g(
            "plus",
            "+",
            4.4,
            [
                line(0.0, 4.5, 4.4, 4.5),
                line(2.2, 2.3, 2.2, 6.7),
            ],
        )
    )
    g.append(
        _g(
            "comma",
            ",",
            0.8,
            [
                dot(0.6, 0.1, radius_scale=0.62),
                cubic((0.7, 0.0), (0.7, -1.0), (0.3, -1.6), (-0.2, -2.0)),
            ],
            lsb=1.0,
            rsb=1.0,
        )
    )
    g.append(
        _g(
            "hyphen",
            "-",
            3.6,
            [line(0.0, 4.5, 3.6, 4.5)],
            lsb=0.9,
            rsb=0.9,
        )
    )
    g.append(
        _g(
            "period",
            ".",
            0.0,
            [dot(0.0, 0.1, radius_scale=0.64)],
            lsb=1.1,
            rsb=1.1,
        )
    )
    g.append(
        _g(
            "slash",
            "/",
            3.4,
            [line(0.0, -0.4, 3.4, 9.4)],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "colon",
            ":",
            0.0,
            [
                dot(0.0, 0.2, radius_scale=0.62),
                dot(0.0, 5.2, radius_scale=0.62),
            ],
            lsb=1.1,
            rsb=1.1,
        )
    )
    g.append(
        _g(
            "semicolon",
            ";",
            0.8,
            [
                dot(0.6, 5.2, radius_scale=0.62),
                dot(0.6, 0.1, radius_scale=0.62),
                cubic((0.7, 0.0), (0.7, -1.0), (0.3, -1.6), (-0.2, -2.0)),
            ],
            lsb=1.0,
            rsb=1.0,
        )
    )
    g.append(
        _g(
            "less",
            "<",
            4.4,
            [poly((4.4, 7.0), (0.0, 4.5), (4.4, 2.0))],
        )
    )
    g.append(
        _g(
            "equal",
            "=",
            4.4,
            [line(0.0, 5.7, 4.4, 5.7), line(0.0, 3.3, 4.4, 3.3)],
        )
    )
    g.append(
        _g(
            "greater",
            ">",
            4.4,
            [poly((0.0, 7.0), (4.4, 4.5), (0.0, 2.0))],
        )
    )
    g.append(
        _g(
            "question",
            "?",
            4.2,
            [
                arc(2.1, 7.0, 2.1, 2.0 + OV, -35, 175),
                cubic((3.82, 5.85), (3.0, 5.0), (2.1, 4.6), (2.1, 2.7)),
                dot(2.1, 0.1, radius_scale=0.62),
            ],
        )
    )
    g.append(
        _g(
            "at",
            "@",
            7.4,
            [
                # inner 'a' bowl
                ellipse(3.6, 4.5, 1.45, 1.65),
                line(5.05, 6.1, 5.05, 3.2),
                arc(6.22, 3.2, 1.18, 1.25, 180, 360),
                # outer spiral
                arc(3.7, 4.5, 3.7, 4.0, 0, 315),
                line(7.4, 3.2, 7.4, 4.5),
            ],
        )
    )
    g.append(
        _g(
            "bracketleft",
            "[",
            2.0,
            [poly((2.0, 9.5), (0.0, 9.5), (0.0, -0.9), (2.0, -0.9))],
            lsb=0.9,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "backslash",
            "\\",
            3.4,
            [line(0.0, 9.4, 3.4, -0.4)],
            lsb=0.7,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "bracketright",
            "]",
            2.0,
            [poly((0.0, 9.5), (2.0, 9.5), (2.0, -0.9), (0.0, -0.9))],
            lsb=0.7,
            rsb=0.9,
        )
    )
    g.append(
        _g(
            "asciicircum",
            "^",
            3.8,
            [poly((0.0, 6.2), (1.9, 9.0), (3.8, 6.2))],
        )
    )
    g.append(
        _g(
            "underscore",
            "_",
            4.8,
            [line(0.0, -1.6, 4.8, -1.6)],
            lsb=0.5,
            rsb=0.5,
        )
    )
    g.append(
        _g(
            "grave",
            "`",
            1.8,
            [line(0.0, 9.2, 1.8, 7.6)],
        )
    )
    g.append(
        _g(
            "braceleft",
            "{",
            2.4,
            [
                arc(2.4, 8.3, 1.2, 1.2, 90, 180),
                line(1.2, 8.3, 1.2, 5.5),
                arc(0.0, 5.5, 1.2, 1.2, 270, 360),
                arc(0.0, 3.1, 1.2, 1.2, 0, 90),
                line(1.2, 3.1, 1.2, 0.3),
                arc(2.4, 0.3, 1.2, 1.2, 180, 270),
            ],
            lsb=0.8,
            rsb=0.7,
        )
    )
    g.append(
        _g(
            "bar",
            "|",
            0.0,
            [line(0.0, -1.2, 0.0, 9.6)],
            lsb=1.1,
            rsb=1.1,
        )
    )
    g.append(
        _g(
            "braceright",
            "}",
            2.4,
            [
                arc(0.0, 8.3, 1.2, 1.2, 0, 90),
                line(1.2, 8.3, 1.2, 5.5),
                arc(2.4, 5.5, 1.2, 1.2, 180, 270),
                arc(2.4, 3.1, 1.2, 1.2, 90, 180),
                line(1.2, 3.1, 1.2, 0.3),
                arc(0.0, 0.3, 1.2, 1.2, 270, 360),
            ],
            lsb=0.7,
            rsb=0.8,
        )
    )
    g.append(
        _g(
            "asciitilde",
            "~",
            4.8,
            [
                cubic((0.0, 4.3), (1.0, 6.2), (1.8, 6.0), (2.4, 4.5)),
                cubic((2.4, 4.5), (3.0, 3.0), (3.8, 2.8), (4.8, 4.7)),
            ],
        )
    )

    return g
