# IsoPen

English | [简体中文](README.zh-CN.md)

**IsoPen** (*ISO* + *Technical Pen* / *Open*) is a clean-room, **SIL OFL 1.1** parametric **ISO 3098 Type B** technical lettering font family crafted for modern CAD engineering drawings, PDF/SVG/DXF export, and web/WASM viewports.

![IsoPen CAD Specimen](docs/specimen_cad.png)

## Why IsoPen?

Most existing ISO 3098 CAD fonts fall into one of three blockers for modern open and commercial CAD software (such as SolidCraft, FreeCAD, KiCad, or web-based CAD):

- **Proprietary** (`ISOCPEUR`, `SWISO`, commercial `Isonorm`) — cannot be redistributed or bundled.
- **Copyleft** (`osifont` under GPL/LGPL) — incompatible with permissive / proprietary CAD applications.
- **Single-line / unclosed stroke fonts** — designed for CNC plotters/engravers rather than filled TrueType/OpenType outline renderers.

**IsoPen** solves this from first principles:

- **100% Clean-Room & SIL OFL 1.1** (with no Reserved Font Name): Every glyph is programmatically generated from Python centerline geometry derived strictly from ISO 3098 Type B mathematical ratios and expanded via Skia rounded stroke geometry into clean, winding-verified closed outlines. Zero proprietary assets, zero GPL/LGPL sources.
- **Tiny Base Footprint**: `IsoPen-Regular.ttf` is **~38 KB** (`~12 KB` in WOFF2), making it effortless to bundle directly in desktop or WebAssembly CAD apps.
- **True Equal-Stroke 15° Italic**: Centerlines are sheared by 15° *before* rounded stroke expansion, preserving exact uniform stroke width $d = 0.1h$ across diagonals and curves (never distorted like faux oblique).
- **Engineering-Ready Glyph Set (`v0.1.0`, 206 glyphs)**:
  - Complete printable ASCII (`U+0020–U+007E`) with unambiguous `I / l / 1` and `O / 0`
  - **Tabular digits `0–9`** (`advance = 490 = 7d`) for crisp tolerance & BOM column alignment
  - Mechanical & hole-callout symbols: `⌀`, `Ø`, `ø`, `⌴`, `⌵`, `↧`, `±`, `°`, `×`, `÷`, `≤`, `≥`, `≠`, `≈`, `¹`, `²`, `³`, `′`, `″`, `‰`
  - ISO 1101 GD&T symbols: `⌖`, `○`, `⌭`, `⏤`, `⏥`, `⌒`, `⌓`, `∥`, `⊥`, `∠`, `↗`, `⌰`, `◎`, `⌯`, `⌮`, `⌳`, `□`, `△`, `▽`
  - Greek engineering letters (`Γ Δ Θ Λ Π Σ Φ Ψ Ω`, `α β γ δ ε η θ λ μ µ π ρ σ τ φ ω`) & core European Latin-1 accented letters (`Ä Ö Ü ß É Ç Ñ Å`, etc.)

## ISO 3098 Type B Metrics

| Parameter | ISO 3098 Ratio | Font Units (`UPM = 1000`) | Example at `h = 3.5 mm` |
| :--- | :---: | :---: | :---: |
| Nominal cap height $h$ (`sCapHeight`) | $10d$ | `700` | `3.50 mm` |
| Stroke thickness $d$ (round cap & join) | $1d$ | `70` | `0.35 mm` |
| Lowercase x-height $c_1$ (`sxHeight`) | $7d$ | `490` | `2.45 mm` |
| Descender depth $c_2$ | $3d$ | `210` | `1.05 mm` |
| Character spacing $a$ (`LSB + RSB`) | $2d$ | `140` | `0.70 mm` |
| Tabular digit advance (`0–9`) | $7d$ | `490` | `2.45 mm` |
| Word spacing $e$ | $6d$ | `420` | `2.10 mm` |
| Italic slant angle | $15^\circ$ ($75^\circ$ from baseline) | `-15.0°` | Equal-width `0.35 mm` |

Because `UPM = 1000` and `sCapHeight = 700` (with uppercase `H` outer bounds strictly at `[0, 700]`), CAD renderers that scale text by `cap_mm / capHeight` automatically produce exact ISO 3098 pen widths (`0.25`, `0.35`, `0.50`, `0.70 mm`).

## Prebuilt Fonts (`v0.1.0`)

Ready-to-install fonts are located in [`dist/`](dist/):

| File | Style | Format | Typical Use |
| :--- | :--- | :--- | :--- |
| [`dist/IsoPen-Regular.ttf`](dist/IsoPen-Regular.ttf) | Regular (Upright) | TrueType | Desktop CAD, OS install, PDF embedding |
| [`dist/IsoPen-Italic.ttf`](dist/IsoPen-Italic.ttf) | 15° Italic | TrueType | ISO 3098 Type B slanted / GB drawings |
| [`dist/IsoPen-Regular.otf`](dist/IsoPen-Regular.otf) | Regular (Upright) | OpenType CFF | Print, vector graphics, DTP |
| [`dist/IsoPen-Italic.otf`](dist/IsoPen-Italic.otf) | 15° Italic | OpenType CFF | Print, vector graphics, DTP |
| [`dist/IsoPen-Regular.woff2`](dist/IsoPen-Regular.woff2) | Regular (Upright) | WOFF2 | Web & WASM CAD viewers |
| [`dist/IsoPen-Italic.woff2`](dist/IsoPen-Italic.woff2) | 15° Italic | WOFF2 | Web & WASM CAD viewers |

## Complete Glyph Sheet

![IsoPen Glyph Contact Sheet](docs/specimen_grid.png)

## Roadmap

- **`v0.1.x` — IsoPen Base (Current)**: Core ISO 3098 Type B Latin, tabular digits, Greek, Latin-1 accents, hole callout & GD&T symbols, Regular + 15° Italic.
- **`v0.2.x` — Refinement & Extended Coverage**: Kerning & optical polish from live CAD drawing testing, plus extended Latin/Cyrillic (GOST) symbols as needed.
- **Tier 1 Regional Package — `IsoPen GB` / `IsoPen SC` (Planned)**: A companion **SIL OFL 1.1** Chinese engineering package pairing the exact `IsoPen` base (`UPM = 1000`, `capHeight = 700`) with GB/T 14691 narrow FangSong (长仿宋, ~0.7 width-to-height ratio) derived cleanly from OFL-licensed open FangSong sources (e.g., [Zhuque Fangsong](https://github.com/TrionesType/zhuque)), enabling seamless Latin-to-CJK upgrades with zero metric shift.

## Building from Source

Requires Python `>= 3.10`.

```bash
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

pip install fonttools skia-pathops brotli pillow
python -m src.build
```

The build script compiles `.ttf`, `.otf`, and `.woff2` into `dist/`, runs automated verification (UPM, `sCapHeight`, `sxHeight`, exact `H` y-bounds, tabular digit advances, and TTF CW / OTF CCW winding checks), and renders specimen sheets into `docs/`.

## License

Copyright (c) 2026 IsoPen Project Authors.

Licensed under the **SIL Open Font License, Version 1.1** (see [`LICENSE`](LICENSE)), with **no Reserved Font Name** so CAD tools, web apps, and downstream distributions can embed, subset, or extend IsoPen freely under OFL 1.1.
