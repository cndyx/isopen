from __future__ import annotations

from .engine import GlyphDef, arc, cubic, dot, line, poly
from .glyph_helpers import _g


def build_lowercase() -> list[GlyphDef]:
    g: list[GlyphDef] = []

    # ------------------------------------------------------------------
    # Lowercase a..z (strict ISO 3098-1:2015 / ISO 3098-2:2000 Type B grid:
    #   x-height gy = 0..6, ascenders to 9, descenders to -3, flat caps + quarter-circle corners)
    # ------------------------------------------------------------------
    g.append(
        _g(
            "a",
            "a",
            4.0,
            [
                line(0.6, 6.0, 2.2, 6.0),
                arc(2.2, 4.2, 1.8, 1.8, 0, 90),
                line(4.0, 4.2, 4.0, 0.0),
                line(4.0, 3.2, 1.6, 3.2),
                arc(1.6, 1.6, 1.6, 1.6, 90, 270),
                line(1.6, 0.0, 4.0, 0.0),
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
                line(0.0, 6.0, 2.2, 6.0),
                arc(2.2, 4.2, 1.8, 1.8, 0, 90),
                line(4.0, 1.8, 4.0, 4.2),
                arc(2.2, 1.8, 1.8, 1.8, 270, 360),
                line(0.0, 0.0, 2.2, 0.0),
            ],
        )
    )
    g.append(
        _g(
            "c",
            "c",
            3.8,
            [
                line(3.8, 6.0, 2.0, 6.0),
                arc(2.0, 4.0, 2.0, 2.0, 90, 180),
                line(0.0, 4.0, 0.0, 2.0),
                arc(2.0, 2.0, 2.0, 2.0, 180, 270),
                line(2.0, 0.0, 3.8, 0.0),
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
                line(4.0, 6.0, 1.8, 6.0),
                arc(1.8, 4.2, 1.8, 1.8, 90, 180),
                line(0.0, 1.8, 0.0, 4.2),
                arc(1.8, 1.8, 1.8, 1.8, 180, 270),
                line(1.8, 0.0, 4.0, 0.0),
            ],
        )
    )
    # e: official ISO 3098-1:2015 Figure 2 — flat bottom on baseline, straight left wall, horizontal crossbar
    g.append(
        _g(
            "e",
            "e",
            4.0,
            [
                line(4.0, 0.0, 2.0, 0.0),
                arc(2.0, 2.0, 2.0, 2.0, 180, 270),
                line(0.0, 2.0, 0.0, 4.0),
                arc(2.0, 4.0, 2.0, 2.0, 0, 180),
                poly((4.0, 4.0), (4.0, 3.0), (0.0, 3.0)),
            ],
        )
    )
    # f: official ISO 3098-2 / 3098-5 (106/00) — asymmetric ~1:2 crossbar (0.9 left, 1.7 right under hook)
    g.append(
        _g(
            "f",
            "f",
            2.8,
            [
                line(0.9, 0.0, 0.9, 7.8),
                arc(2.1, 7.8, 1.2, 1.2, 90, 180),
                line(2.1, 9.0, 2.8, 9.0),
                line(0.0, 6.0, 2.6, 6.0),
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
                line(4.0, 6.0, 4.0, -1.2),
                arc(2.2, -1.2, 1.8, 1.8, -90, 0),
                line(2.2, -3.0, 0.6, -3.0),
                line(4.0, 6.0, 1.8, 6.0),
                arc(1.8, 4.2, 1.8, 1.8, 90, 180),
                line(0.0, 1.8, 0.0, 4.2),
                arc(1.8, 1.8, 1.8, 1.8, 180, 270),
                line(1.8, 0.0, 4.0, 0.0),
            ],
        )
    )
    # h: official ISO 3098-1:2015 Figure 2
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
    # i: ISO 3098-2 (3A unified 1.08d round dot, top flush with cap height 10d = 700)
    g.append(
        _g(
            "i",
            "i",
            0.0,
            [
                line(0.0, 0.0, 0.0, 6.0),
                dot(0.0, 8.96, radius_scale=0.54),
            ],
            lsb=1.1,
            rsb=1.1,
        )
    )
    # j: ISO 3098-2 (3A unified 1.08d round dot, top flush with cap height 10d = 700)
    g.append(
        _g(
            "j",
            "j",
            1.8,
            [
                line(1.8, 6.0, 1.8, -1.6),
                arc(0.4, -1.6, 1.4, 1.4, -90, 0),
                line(0.4, -3.0, 0.0, -3.0),
                dot(1.8, 8.96, radius_scale=0.54),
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
                line(0.0, 2.0, 3.8, 6.0),
                line(1.52, 3.6, 3.8, 0.0),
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
                arc(2.0, 4.0, 2.0, 2.0, 0, 180),
                arc(2.0, 2.0, 2.0, 2.0, 180, 360),
            ],
        )
    )
    # p: official ISO 3098-1:2015 Figure 2 — flat top/bottom + straight right wall + r=1.8 corners
    g.append(
        _g(
            "p",
            "p",
            4.0,
            [
                line(0.0, 6.0, 0.0, -3.0),
                line(0.0, 6.0, 2.2, 6.0),
                arc(2.2, 4.2, 1.8, 1.8, 0, 90),
                line(4.0, 1.8, 4.0, 4.2),
                arc(2.2, 1.8, 1.8, 1.8, 270, 360),
                line(0.0, 0.0, 2.2, 0.0),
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
                line(4.0, 6.0, 1.8, 6.0),
                arc(1.8, 4.2, 1.8, 1.8, 90, 180),
                line(0.0, 1.8, 0.0, 4.2),
                arc(1.8, 1.8, 1.8, 1.8, 180, 270),
                line(1.8, 0.0, 4.0, 0.0),
            ],
        )
    )
    # r: official ISO 3098-2 / 3098-5 (118/00) — clean 90-deg top-left corner + flat top + right quarter-turn
    g.append(
        _g(
            "r",
            "r",
            2.4,
            [
                poly((0.0, 0.0), (0.0, 6.0), (1.5, 6.0)),
                arc(1.5, 5.1, 0.9, 0.9, 0, 90),
            ],
            rsb=0.7,
        )
    )
    # s: official ISO 3098-2:2000 / 3098-5 — flat-crowned & flat-bottomed lowercase s (G1 smooth)
    g.append(
        _g(
            "s",
            "s",
            3.8,
            [
                cubic((3.48, 5.62), (2.95, 5.95), (2.45, 6.0), (1.85, 6.0)),
                cubic((1.85, 6.0), (0.80, 6.0), (0.0, 5.45), (0.0, 4.62)),
                cubic((0.0, 4.62), (0.0, 3.80), (0.55, 3.50), (1.2, 3.24)),
                line(1.2, 3.24, 2.6, 2.68),
                cubic((2.6, 2.68), (3.25, 2.42), (3.8, 2.12), (3.8, 1.38)),
                cubic((3.8, 1.38), (3.8, 0.55), (3.00, 0.0), (1.9, 0.0)),
                cubic((1.9, 0.0), (1.1, 0.0), (0.6, 0.14), (0.15, 0.44)),
            ],
        )
    )
    # t: official ISO 3098-2 / 3098-5 (120/00) — asymmetric ~1:2 crossbar (0.9 left, 1.9 right over foot)
    g.append(
        _g(
            "t",
            "t",
            2.8,
            [
                line(0.9, 9.0, 0.9, 1.3),
                arc(2.2, 1.3, 1.3, 1.3, 180, 270),
                line(2.2, 0.0, 2.8, 0.0),
                line(0.0, 6.0, 2.8, 6.0),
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
    # y: official ISO 3098-2 / 3098-5 (125/00) — exact join at (2.0, 0.0) + smooth descender onto flat -3d tail
    g.append(
        _g(
            "y",
            "y",
            4.0,
            [
                line(0.0, 6.0, 2.0, 0.0),
                line(4.0, 6.0, 1.5, -1.5),
                cubic((1.5, -1.5), (1.15, -2.55), (0.80, -3.0), (0.0, -3.0)),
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
    return g
