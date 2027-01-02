# ISOpen

[![License: OFL 1.1](https://img.shields.io/badge/License-SIL_OFL_1.1-blue.svg)](LICENSE)
[![Standard: ISO 3098 Type B](https://img.shields.io/badge/Standard-ISO_3098_Type_B-0f766e.svg)](#metrics)
[![Release](https://img.shields.io/github/v/release/cndyx/isopen)](https://github.com/cndyx/isopen/releases)

English | [简体中文](README.zh-CN.md)

A clean-room, **SIL OFL 1.1** parametric **ISO 3098-1:2015 / ISO 3098-2:2000 Type B** technical lettering font family for CAD drawings (SolidCraft, FreeCAD, KiCad, SolidWorks, AutoCAD, PDF/SVG/DXF, and Web/WASM viewports), shipped in two metric-identical tiers:

1. **`ISOpen` (Base — 219 glyphs, `32.3 KB` TTF / `11.7 KB` WOFF2)**: Pure ISO 3098 Type B Latin, tabular digits `0–9`, Greek, European Latin-1, hole callouts (`⌀ Ø ⌴ ⌵ ↧`), ISO 1101 GD&T symbols, and circled modifiers (`Ⓔ–Ⓤ`), in upright Regular + true equal-stroke 15° Italic.
2. **`ISOpen GB` (`ISOpen 国标长仿宋` — 11,764 glyphs, GB/T 14691 hybrid)**: Metric-identical `ISOpen` base merged with 11,545 CJK ideographs & punctuation derived from SIL OFL 1.1 [Zhuque Fangsong](https://github.com/TrionesType/zhuque) (narrowed to exact GB/T 14691 $1/\sqrt{2} \approx 0.707$ long-FangSong ratio, Skia boolean-union stroke compensated, and horizontally centered). Upright `Regular` pairs upright ISO + upright Han; `Italic` pairs 75° sloped ISO + upright Han per GB/T 14691.

![ISOpen CAD Specimen](docs/specimen_cad.png)

![ISOpen GB Specimen](docs/specimen_gb.png)

## Highlights

- **Strict ISO 3098-1:2015 / ISO 3098-2:2000 Modular Grid (`v0.2.0`)**: Zero overshoot (`OV = 0`), flat-top/flat-bottom straight-wall bowls (`3, 5, 6, 8, 9, B, C, D, G, J, P, R, a, b, c, d, e, g, h, n, p, q, u`), pure continuous ellipse `0`, shortened `5` top bar (`-0.5d`), full semicircle `P`/`R`, flattened-crown `S`/`s`, `7.0d` diameter `⌀` (`U+2300`), and automated **0 join-seam** + **exact tabular symmetry** build gates.
- **100% Clean-Room & Permissive (`SIL OFL 1.1`)**: Zero proprietary outlines, zero GPL/LGPL sources, **no Reserved Font Name** (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for Zhuque Fangsong OFL attribution in `ISOpen GB`).
- **True Equal-Stroke 15° Italic (Cap-Midpoint Pivot)**: Centerlines are sheared around `y = 350` *before* stroke expansion, keeping exact $d = 0.1h$ stroke width while eliminating right overhang into following upright CJK characters.
- **Drop-In Latin → GB/T 14691 Upgrade**: Both `ISOpen` and `ISOpen GB` share identical `UPM = 1000`, `sCapHeight = 700`, `sxHeight = 490`, and Latin/numeric/symbol advance widths—upgrading a drawing from `ISOpen` to `ISOpen GB` causes zero dimension reflow.

## Download

Grab the release ZIP archives from [**GitHub Releases**](https://github.com/cndyx/isopen/releases):

- **`ISOpen-v0.2.0.zip`** — Lightweight ISO 3098 base package (`.ttf`, `.otf`, `.woff2`) — also tracked directly in [`dist/`](dist/):
  - Desktop / PDF: [`ISOpen-Regular.ttf`](dist/ISOpen-Regular.ttf) · [`ISOpen-Italic.ttf`](dist/ISOpen-Italic.ttf)
  - OpenType CFF: [`ISOpen-Regular.otf`](dist/ISOpen-Regular.otf) · [`ISOpen-Italic.otf`](dist/ISOpen-Italic.otf)
  - Web / WASM: [`ISOpen-Regular.woff2`](dist/ISOpen-Regular.woff2) · [`ISOpen-Italic.woff2`](dist/ISOpen-Italic.woff2)
- **`ISOpenGB-v0.2.0.zip`** — Full GB/T 14691 Chinese/ISO hybrid package (`ISOpenGB-Regular/Italic` `.ttf` & `.woff2`, 11,764 glyphs, distributed via GitHub Releases to keep git clone size tiny).

## Metrics

| Parameter | Ratio | Units (`UPM = 1000`) | At `h = 3.5 mm` |
| :--- | :---: | :---: | :---: |
| Cap height $h$ (`sCapHeight`) | $10d$ | `700` | `3.50 mm` |
| Stroke width $d$ (round cap/join) | $1d$ | `70` | `0.35 mm` |
| Lowercase x-height $c_1$ / descender $c_2$ | $7d$ / $3d$ | `490` / `210` | `2.45` / `1.05 mm` |
| Tabular digits `0–9` / spacing $a$ / word $e$ | $7d$ / $2d$ / $6d$ | `490` / `140` / `420` | `2.45` / `0.70` / `2.10 mm` |
| Italic angle (pivoted at `y = 350`) | $15^\circ$ | `-15.0°` | Equal `0.35 mm` |
| `ISOpen GB` Han median ink / advance | $1/\sqrt{2}$ (`0.707`) | `516 × 729` / `adv 619` | GB/T 14691 长仿宋 |

<details>
<summary>Complete Base Glyph Contact Sheet (219 glyphs)</summary>

![ISOpen Glyph Contact Sheet](docs/specimen_grid.png)

</details>

## Roadmap

- **`v0.2.0` (Current)**: Strict ISO 3098-1:2015 / ISO 3098-2:2000 high-frequency glyph refactor (`0–9`, `A–Z`, `a–z`, `⌀`, `:`) + first release of **`ISOpen GB`** (GB/T 14691 long-FangSong hybrid).
- **`v0.2.x` (Next)**: Full glyph-by-glyph refinement of punctuation (`?`, `$`, `©`, `;` & unified dot sizing), Greek (`γ`, `ε`, `μ`), and ISO 7083:2021 / ISO 3040:2016 GD&T & hole symbols (`⌭`, `⌵`, `⏥`, `∥`, `↗`, `⌰`, `⌲`, `⌳`).
- **`v0.3.x` (Planned)**: Cyrillic (GOST 2.304) and additional CAD symbols.

## Build from Source

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m pytest -q

# 1) Build ISOpen base (~1s)
python -m src.build

# 2) Build ISOpen GB hybrid (requires ZhuqueFangsong-Regular.ttf under third_party/zhuque/)
python -m src.build_gb
```

## License

Copyright (c) 2026 ISOpen Project Authors. Licensed under the [**SIL Open Font License 1.1**](LICENSE) (no Reserved Font Name). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for third-party SIL OFL 1.1 notices used in `ISOpen GB`.
