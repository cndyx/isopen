# Changelog

## v0.2.0 (2026-12-30)

Major **ISO 3098-1:2015 / ISO 3098-2:2000** high-frequency glyph refactor and inaugural **`ISOpen GB`** (GB/T 14691 long-FangSong hybrid) release:

### Strict ISO 3098-1:2015 / ISO 3098-2:2000 Type B Refactor
- **Zero overshoot (`OV = 0.0`)** on the strict `10d` modular drafting grid (`h = 700`, `c₁ = 490`, `c₂ = 210`, `d = 70`).
- **Numerals `0–9` & superscripts `¹ ² ³`**:
  - `0`: replaced capsule stadium with pure continuous ISO 3098-5 (`201`) ellipse (`5.0d × 10.0d`, clearly distinct from `O`).
  - `1`: shortened angled flag from `2.2 × 2.2` to `1.8 × 1.8` (`202`), staying cleanly above the `7d` line.
  - `3, 5, 6, 8, 9`: flat tops/bottoms + straight vertical walls + quarter-circle corners matching **ISO 3098-1:2015 Fig 3**; shortened `5` top bar by `0.5d` (`4.0 → 3.5`).
  - `¹ ² ³`: derived proportionally from the refactored `1`, `2`, `3` skeletons.
- **Uppercase `A–Z` & Lowercase `a–z`**:
  - `E, F, L`: exact `5.0d` outer width (`4.0`), raised `E`/`F` middle bar to `gy = 5.0`, equal `5.0d` bars on `F`.
  - `J`: narrowed to `4.0d` outer width (`3.0`), removing excessive foot length.
  - `K, M`: aligned branch junction and center V height (`y = 4.2`) to **ISO 3098-1:2015 Fig 3**.
  - `P, R`: full semicircle upper bowl (`r = 2.5`, `gy = 4.0..9.0`) with `R` leg departing from `arc(-78°)` matching **ISO 3098-1:2015 Fig 2**.
  - `Q`: extended 45° tail `+1.0d` past the right wall (`x = 6.0`).
  - `S, s`: G1-smooth flattened crown & flat base with crisp diagonal spine.
  - `a, b, c, d, e, f, g, h, i, j, k, m, n, o, p, q, r, t, u, y`: strict flat-top/bottom + quarter-circle grid geometry; `1:2` asymmetric right-leaning crossbars on `f`/`t`; clean `90°` top-left corner on `r`; baseline-joined horizontal descender tail on `y`; `i`/`j` dots flush with `10d = 700`.
- **High-frequency symbols**:
  - `⌀` (`U+2300` Diameter): enlarged circle from `6.5d` to standard `7.0d` (`r = 3.0 = 0.7h`) with full-cap `73.3°` slash (remains upright-legible `58°` in 75° Italic).
  - `:` (`U+003A` Colon): tightened to ISO 3098-2 compact round dots (`1.08d`, centered at `0.6 / 4.4`) for clean `1:2` / `1:10` scale annotations.
- **Engine & build gates**:
  - Shifted 15° italic shear pivot to cap-height midpoint `y = 350.0` (eliminating italic overhang into upright CJK).
  - Added exact trigonometric `arc_pt()` joins, permanent `validate_skeleton_continuity()` (**0 join seams** across all 219 glyphs), and tabular digit `LSB = RSB` symmetry checks.
  - Compacted `ISOpen-Regular.ttf` further to **`32.3 KB`** (`11.7 KB` WOFF2).

### New: `ISOpen GB` (`ISOpen 国标长仿宋` — GB/T 14691 Hybrid Edition)
- Added `src/build_gb.py` and `THIRD_PARTY_NOTICES.md` combining identical `ISOpen` base glyphs with 11,545 CJK Han/punctuation glyphs derived from SIL OFL 1.1 **Zhuque Fangsong v0.212** (`TrionesType/zhuque`).
- Calibrated to exact GB/T 14691 long-FangSong proportions (`sy = 0.81`, `width_ratio = 0.71`, `dy = +66`, Skia `PathOp.UNION` stroke compensation `embolden = 5.5`, Han horizontal cell centering): median Han ink `515.7 × 729.2` (**aspect ratio `0.707` = $1/\sqrt{2}$**), `adv = 619`, `11,764` glyphs total.
- Regular = upright ISO + upright Han; Italic = 75° sloped ISO + upright Han. Distributed in `.ttf` (`11.7 MB`) and `.woff2` (`5.5 MB`) via GitHub Releases (`ISOpenGB-v0.2.0.zip`).

## v0.1.1 (2026-12-29)

Visual QA refinements from live **SolidCraft 0.75.0** ISO A3 drawing tests (PNG & PDF export):

- **Added 13 standard Unicode GD&T / CAD symbols** (`206 → 219` glyphs):
  - `⌲` (`U+2332` Conical Taper), `⌱` (`U+2331` Dimension Origin), `↔` (`U+2194` Between)
  - 10 ISO 1101 / ASME Y14.5 circled single-letter modifiers: `Ⓔ` `Ⓕ` `Ⓘ` `Ⓛ` `Ⓜ` `Ⓟ` `Ⓡ` `Ⓢ` `Ⓣ` `Ⓤ` (`U+24BA–U+24CA`), preventing OS color Emoji fallback on `Ⓜ`
- **Symbol spacing & clarity refinements at 2.5–3.5 mm paper sizes**:
  - Widened internal clearance on `⌭` (`U+232D` Cylindricity) and `⌰` (`U+2330` Total Runout)
  - Separated the lower rings on `‰` (`U+2030` Per Mille) and cleaned a redundant stem stroke in `μ`/`µ`
- **Contour compaction (`conic_tol = 1.0`, `Cu2Qu max_err = 1.0`)**:
  - Reduced average outline points/glyph to `44.8` while preserving exact `BoundsPen` cap-height extrema `[0, 700]`
  - Shrunk `ISOpen-Regular.ttf` from `38.5 KB → 35.1 KB` and `ISOpen-Regular.otf` from `54.8 KB → 44.2 KB` (even with 13 added glyphs), and cut SolidCraft Type 3 PDF export size by ~14.5%

## v0.1.0 (2026-12-29)

- Initial clean-room **SIL OFL 1.1** parametric **ISO 3098 Type B** release (206 glyphs, Regular + true equal-stroke 15° Italic in `.ttf`, `.otf`, `.woff2`).
