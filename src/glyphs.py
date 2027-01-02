"""Assemble the shared base repertoire for both font families."""

from .engine import GlyphDef
from .glyphs_ascii import build_ascii_glyphs
from .glyphs_latin_ext import build_latin_ext_glyphs
from .glyphs_symbols import build_symbol_glyphs


def collect_all_glyphs() -> list[GlyphDef]:
    ascii_g = build_ascii_glyphs()
    by_name = {g.name: g for g in ascii_g}
    latin_ext = build_latin_ext_glyphs(by_name)
    symbols = build_symbol_glyphs(by_name)
    all_g = ascii_g + latin_ext + symbols

    # Sanity-check unique names and unique codepoints
    seen_names: set[str] = set()
    seen_cps: dict[int, str] = {}
    for g in all_g:
        if g.name in seen_names:
            raise ValueError(f"Duplicate glyph name: {g.name}")
        seen_names.add(g.name)
        for cp in g.codepoints:
            if cp in seen_cps:
                raise ValueError(f"Duplicate codepoint U+{cp:04X}: {seen_cps[cp]} vs {g.name}")
            seen_cps[cp] = g.name
    return all_g
