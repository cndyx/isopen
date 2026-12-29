# ISOpen

[![License: OFL 1.1](https://img.shields.io/badge/License-SIL_OFL_1.1-blue.svg)](LICENSE)
[![Standard: ISO 3098 Type B](https://img.shields.io/badge/Standard-ISO_3098_Type_B-0f766e.svg)](#核心度量)
[![Release](https://img.shields.io/github/v/release/cndyx/isopen)](https://github.com/cndyx/isopen/releases)

[English](README.md) | 简体中文

一套 **100% 净室开发、SIL OFL 1.1 开源许可**的参数化 **ISO 3098 Type B** 工程制图字体，适用于 SolidCraft、FreeCAD、KiCad、SolidWorks、AutoCAD 以及 PDF/SVG/DXF 与 Web/WASM 工程图渲染。

![ISOpen CAD Specimen](docs/specimen_cad.png)

## 特性

- **净室开源（`SIL OFL 1.1`，无保留字体名）**：全部字形由 Python 参数化骨架代码结合 Skia 圆头等宽扩边生成，零商业资产、零 GPL/LGPL 代码，可自由嵌入和裁剪子集。
- **极轻量底包**：`ISOpen-Regular.ttf` 仅 **~35 KB**（WOFF2 仅 **~12 KB**），适合桌面端与 WebAssembly CAD 直接内置。
- **真·等宽 15° 斜体**：先对骨架中线做 15° 错切再等宽扩边，斜线与圆弧严格保持 $d = 0.1h$ 针管笔线宽。
- **219 个机械工程字形（`v0.1.1`）**：完整 ASCII、**等宽表格数字 `0–9`**、孔标注（`⌀ Ø ⌴ ⌵ ↧`）、锥度/原点/之间（`⌲ ⌱ ⌳ ↔`）、ISO 1101 形位公差（`⌖ ○ ⌭ ⏤ ⏥ ⌒ ⌓ ∥ ⊥ ∠ ↗ ⌰ ◎ ⌯ ⌮ □`）与带圈修饰符（`Ⓔ Ⓕ Ⓘ Ⓛ Ⓜ Ⓟ Ⓡ Ⓢ Ⓣ Ⓤ`）、公差运算符号、希腊字母与欧标拉丁字母。

## 下载

前往 [**GitHub Releases**](https://github.com/cndyx/isopen/releases) 下载完整压缩包，或在 [`dist/`](dist/) 中单独获取：

- **桌面 CAD / PDF**：[`ISOpen-Regular.ttf`](dist/ISOpen-Regular.ttf) · [`ISOpen-Italic.ttf`](dist/ISOpen-Italic.ttf)
- **OpenType CFF**：[`ISOpen-Regular.otf`](dist/ISOpen-Regular.otf) · [`ISOpen-Italic.otf`](dist/ISOpen-Italic.otf)
- **Web / WASM**：[`ISOpen-Regular.woff2`](dist/ISOpen-Regular.woff2) · [`ISOpen-Italic.woff2`](dist/ISOpen-Italic.woff2)

## 核心度量

| 参数 | ISO 3098 比例 | 字体单位（`UPM = 1000`） | `h = 3.5 mm` 实测 |
| :--- | :---: | :---: | :---: |
| 名义字高 $h$（`sCapHeight`） | $10d$ | `700` | `3.50 mm` |
| 等宽笔画 $d$（圆头圆角） | $1d$ | `70` | `0.35 mm` |
| 小写 x 字高 $c_1$ / 下伸部 $c_2$ | $7d$ / $3d$ | `490` / `210` | `2.45` / `1.05 mm` |
| 等宽数字 `0–9` / 字距 $a$ / 词距 $e$ | $7d$ / $2d$ / $6d$ | `490` / `140` / `420` | `2.45` / `0.70` / `2.10 mm` |
| 斜体倾角 | $15^\circ$ | `-15.0°` | 等宽 `0.35 mm` |

<details>
<summary>完整字形一览表（219 个字形）</summary>

![ISOpen Glyph Contact Sheet](docs/specimen_grid.png)

</details>

## 路线图

- **`v0.1.x` — 底包**：ISO 3098 Type B 拉丁、等宽数字、希腊、欧标重音、孔标注与 GD&T 符号（正体 + 15° 斜体）。
- **`v0.2.x` — 打磨与扩展**：基于真实 CAD 图纸微调字距与细节，按需补充西里尔（GOST）等字符。
- **`ISOpen GB / SC`（规划中）**：国标长仿宋扩展包——沿用完全一致的 `ISOpen` 度量，融合基于 SIL OFL 1.1 开源仿宋（如[朱雀仿宋](https://github.com/TrionesType/zhuque)）按 GB/T 14691 窄化（宽/高比约 `0.7`）的长仿宋汉字，实现西文底包到国标中英混排零位移升级。

## 从源码构建

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install fonttools skia-pathops brotli pillow
python -m src.build
```

## 开源许可

Copyright (c) 2026 ISOpen Project Authors. 基于 [**SIL Open Font License 1.1**](LICENSE) 许可开源（未声明保留字体名）。
