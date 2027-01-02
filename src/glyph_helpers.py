from __future__ import annotations

from .engine import GlyphDef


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
