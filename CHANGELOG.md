# Changelog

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
