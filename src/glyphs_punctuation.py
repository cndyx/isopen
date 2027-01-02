from __future__ import annotations

from .engine import GlyphDef, arc, arc_pt, circle, cubic, dot, ellipse, line, poly
from .glyph_helpers import _g
from .metrics import OV


def build_punctuation() -> list[GlyphDef]:
    g: list[GlyphDef] = []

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
                line(*arc_pt(2.15, 2.1, 2.15, 2.1 + OV, 340), 5.2, 3.6),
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
    # colon: ISO 3098-2:2000 Type B — two compact round dots (~1.08d), cleanly centered for ratios (1:2)
    g.append(
        _g(
            "colon",
            ":",
            0.0,
            [
                dot(0.0, 0.6, radius_scale=0.54),
                dot(0.0, 4.4, radius_scale=0.54),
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
                cubic(arc_pt(2.1, 7.0, 2.1, 2.0 + OV, -35), (3.0, 5.0), (2.1, 4.6), (2.1, 2.7)),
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
                arc(6.225, 3.2, 1.175, 1.25, 180, 360),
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
