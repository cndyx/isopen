from __future__ import annotations

from .engine import GlyphDef, arc, arc_pt, cubic, ellipse, line, poly
from .glyph_helpers import _s
from .metrics import OV


def build_greek() -> list[GlyphDef]:
    g: list[GlyphDef] = []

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
                line(*arc_pt(3.0, 5.2, 2.9, 3.8 + OV, 232), 1.9, 0.0),
                line(*arc_pt(3.0, 5.2, 2.9, 3.8 + OV, -52), 4.1, 0.0),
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
                cubic((1.5, 6.0 + OV), (2.6, 6.0 + OV), (3.4, 4.2), arc_pt(4.6, 0.6, 0.45, 0.6, 200)),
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
                arc(2.2, 2.5 - OV / 2, 2.2, 2.5 + OV / 2, -160, 90),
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
                arc(2.0, 4.6 + OV / 2, 1.8, 1.4 + OV / 2, 25, 270),
                line(1.2, 3.2, 2.8, 3.2),
                arc(2.0, 1.6 - OV / 2, 2.0, 1.6 + OV / 2, 90, 335),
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
