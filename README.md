# IsoPen

[![License: OFL 1.1](https://img.shields.io/badge/License-SIL_OFL_1.1-blue.svg)](LICENSE)
[![Standard: ISO 3098 Type B](https://img.shields.io/badge/Standard-ISO_3098_Type_B-0f766e.svg)](#metrics)
[![Release](https://img.shields.io/github/v/release/cndyx/isopen)](https://github.com/cndyx/isopen/releases)

English | [简体中文](README.zh-CN.md)

A clean-room, **SIL OFL 1.1** parametric **ISO 3098 Type B** technical lettering font for CAD drawings (SolidCraft, FreeCAD, KiCad, SolidWorks, AutoCAD, PDF/SVG/DXF, and Web/WASM viewports).

![IsoPen CAD Specimen](docs/specimen_cad.png)

## Highlights

- **100% Clean-Room & Permissive (`SIL OFL 1.1`)**: Generated programmatically from ISO 3098 centerline math and Skia round-cap stroke expansion—zero proprietary assets, zero GPL/LGPL sources, **no Reserved Font Name**.
- **Tiny Footprint**: `IsoPen-Regular.ttf` is **~38 KB** (`~12 KB` WOFF2), ready to bundle directly in desktop or WASM CAD apps.
- **True Equal-Stroke 15° Italic**: Centerlines are sheared *before* stroke expansion, keeping exact $d = 0.1h$ stroke width across diagonals and curves.
- **206 Engineering Glyphs (`v0.1.0`)**: Printable ASCII, **tabular digits `0–9`**, hole-callout (`⌀ Ø ⌴ ⌵ ↧`) & ISO 1101 GD&T (`⌖ ○ ⌭ ⏤ ⏥ ⌒ ⌓ ∥ ⊥ ∠ ↗ ⌰ ◎ ⌯ ⌮ ⌳ □`) symbols, math/tolerance signs, Greek, and core European Latin-1 letters.

## Download

Grab the latest ZIP archive from [**GitHub Releases**](https://github.com/cndyx/isopen/releases), or download individual files from [`dist/`](dist/):

- **Desktop / PDF**: [`IsoPen-Regular.ttf`](dist/IsoPen-Regular.ttf) · [`IsoPen-Italic.ttf`](dist/IsoPen-Italic.ttf)
- **OpenType CFF**: [`IsoPen-Regular.otf`](dist/IsoPen-Regular.otf) · [`IsoPen-Italic.otf`](dist/IsoPen-Italic.otf)
- **Web / WASM**: [`IsoPen-Regular.woff2`](dist/IsoPen-Regular.woff2) · [`IsoPen-Italic.woff2`](dist/IsoPen-Italic.woff2)

## Metrics

| Parameter | Ratio | Units (`UPM = 1000`) | At `h = 3.5 mm` |
| :--- | :---: | :---: | :---: |
| Cap height $h$ (`sCapHeight`) | $10d$ | `700` | `3.50 mm` |
| Stroke width $d$ (round cap/join) | $1d$ | `70` | `0.35 mm` |
| Lowercase x-height $c_1$ / descender $c_2$ | $7d$ / $3d$ | `490` / `210` | `2.45` / `1.05 mm` |
| Tabular digits `0–9` / spacing $a$ / word $e$ | $7d$ / $2d$ / $6d$ | `490` / `140` / `420` | `2.45` / `0.70` / `2.10 mm` |
| Italic angle | $15^\circ$ | `-15.0°` | Equal `0.35 mm` |

<details>
<summary>Complete Glyph Contact Sheet (206 glyphs)</summary>

![IsoPen Glyph Contact Sheet](docs/specimen_grid.png)

</details>

## Roadmap

- **`v0.1.x` — Base**: Core ISO 3098 Type B Latin, digits, Greek, Latin-1, hole callout & GD&T (Regular + 15° Italic).
- **`v0.2.x` — Polish & Extensions**: Optical/kerning refinements from real CAD drawings + Cyrillic (GOST) support.
- **`IsoPen GB / SC` (Planned)**: Companion SIL OFL 1.1 Chinese package pairing identical `IsoPen` metrics with GB/T 14691 narrow FangSong (长仿宋, ~0.7 width-to-height ratio, derived from OFL FangSong such as [Zhuque Fangsong](https://github.com/TrionesType/zhuque)) for zero-shift Latin→CJK upgrades.

## Build from Source

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install fonttools skia-pathops brotli pillow
python -m src.build
```

## License

Copyright (c) 2026 IsoPen Project Authors. Licensed under the [**SIL Open Font License 1.1**](LICENSE) (no Reserved Font Name).
