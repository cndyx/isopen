# IsoPen

[English](README.md) | 简体中文

**IsoPen**（*ISO* + *Technical Pen 针管绘图笔* / *Open*）是一套 **100% 净室开发、SIL OFL 1.1 开源许可**的参数化 **ISO 3098 Type B** 工程制图字体，面向现代 CAD 工程图（SolidCraft、FreeCAD、KiCad、SolidWorks、AutoCAD 及 Web/WASM 制图引擎）。

![IsoPen CAD Specimen](docs/specimen_cad.png)

## 项目初衷

目前工程制图领域常见的 ISO 3098 字体在现代开源或商业 CAD 集成中普遍存在三类障碍：

- **商业闭源字体**（如 `ISOCPEUR`、`SWISO`、商业版 `Isonorm`）—— 存在版权限制，无法随软件分发或嵌入。
- **传染性开源许可**（如 `osifont` 采用 GPL/LGPL）—— 无法被采用宽松协议或商业协议的 CAD 软件直接内置。
- **单线/未闭合雕刻字体** —— 面向 CNC/绘图仪，无法直接用于标准 TrueType / OpenType 闭合轮廓渲染器和 PDF 嵌入。

**IsoPen** 从底层重新构建：

- **100% 净室构建 & SIL OFL 1.1（无保留字体名）**：所有字形均由 Python 参数化骨架代码严格按 ISO 3098 Type B 数学比例生成，再经 Google Skia 引擎以圆头等宽笔触（`ROUND_CAP` / `ROUND_JOIN`）扩边并自动校验轮廓绕向，不引用任何商业字体或 GPL/LGPL 源码。
- **极轻量底包体积**：`IsoPen-Regular.ttf` 仅 **~38 KB**（WOFF2 仅 **~12 KB**），可零负担嵌入桌面端或 WebAssembly CAD 应用。
- **真·等宽 15° 斜体**：对骨架中线先做 15° 错切、**再**进行等宽圆头扩边，确保斜体在斜线与圆弧上依然保持严格的等宽笔画 $d = 0.1h$，彻底避免伪斜体粗细失真。
- **开箱即用的机械工程字符集（`v0.1.0`，共 206 个字形）**：
  - 完整可打印 ASCII（`U+0020–U+007E`），清晰区分 `I / l / 1` 与 `O / 0`
  - **等宽表格数字 `0–9`**（统一步进 `490 = 7d`），尺寸公差与明细表纵向精准对齐
  - 孔标注与机械常用符号：`⌀`、`Ø`、`ø`、`⌴`、`⌵`、`↧`、`±`、`°`、`×`、`÷`、`≤`、`≥`、`≠`、`≈`、`¹`、`²`、`³`、`′`、`″`、`‰`
  - ISO 1101 形位公差（GD&T）符号：`⌖`、`○`、`⌭`、`⏤`、`⏥`、`⌒`、`⌓`、`∥`、`⊥`、`∠`、`↗`、`⌰`、`◎`、`⌯`、`⌮`、`⌳`、`□`、`△`、`▽`
  - 工程常用希腊字母与欧标拉丁字母（`Γ Δ Θ Λ Π Σ Φ Ψ Ω`、`α β γ δ ε η θ λ μ µ π ρ σ τ φ ω`、`Ä Ö Ü ß É Ç Ñ Å` 等）

## ISO 3098 Type B 精确度量

| 参数 | ISO 3098 比例 | 字体单位（`UPM = 1000`） | `h = 3.5 mm` 实际尺寸 |
| :--- | :---: | :---: | :---: |
| 名义字高 $h$（`sCapHeight`） | $10d$ | `700` | `3.50 mm` |
| 等宽笔画线宽 $d$（圆头圆角） | $1d$ | `70` | `0.35 mm` |
| 小写 x 字高 $c_1$（`sxHeight`） | $7d$ | `490` | `2.45 mm` |
| 下伸部深度 $c_2$ | $3d$ | `210` | `1.05 mm` |
| 字符间距 $a$（`LSB + RSB`） | $2d$ | `140` | `0.70 mm` |
| 等宽数字步进（`0–9`） | $7d$ | `490` | `2.45 mm` |
| 词间距 $e$ | $6d$ | `420` | `2.10 mm` |
| 斜体倾角 | $15^\circ$（与基线夹角 $75^\circ$） | `-15.0°` | 等宽 `0.35 mm` |

在 `UPM = 1000`、`sCapHeight = 700`（大写 `H` 外轮廓严格落在 `[0, 700]`）下，按 `cap_mm / capHeight` 缩放字高的 CAD 图纸引擎会自动得到完全符合 ISO 3098 与 GB/T 14691 的针管笔线宽（`0.25` / `0.35` / `0.50` / `0.70 mm`）。

## 预编译字体下载（`v0.1.0`）

可直接下载 [`dist/`](dist/) 目录中的字体文件安装或嵌入使用：

- [`dist/IsoPen-Regular.ttf`](dist/IsoPen-Regular.ttf) — 正体 TrueType（推荐用于桌面 CAD / 系统安装 / PDF 嵌入）
- [`dist/IsoPen-Italic.ttf`](dist/IsoPen-Italic.ttf) — 15° 斜体 TrueType（符合 ISO 3098 Type B 斜体及国标常用斜体标注）
- [`dist/IsoPen-Regular.otf`](dist/IsoPen-Regular.otf) / [`dist/IsoPen-Italic.otf`](dist/IsoPen-Italic.otf) — OpenType CFF
- [`dist/IsoPen-Regular.woff2`](dist/IsoPen-Regular.woff2) / [`dist/IsoPen-Italic.woff2`](dist/IsoPen-Italic.woff2) — Web / WASM 轻量化格式

## 完整字形一览

![IsoPen Glyph Contact Sheet](docs/specimen_grid.png)

## 后续规划

- **`v0.1.x` — IsoPen 底包（当前）**：纯 ISO 3098 Type B 拉丁、等宽数字、希腊、欧标重音、孔标注及 GD&T 符号（正体 + 15° 斜体）。
- **`v0.2.x` — 实战微调与扩展**：根据实际 CAD 图纸测试反馈优化字距与细节，按需补充西里尔（GOST）等符号。
- **Tier 1 区域扩展包 — `IsoPen GB` / `IsoPen SC`（规划中）**：保持与 `IsoPen` 底包完全一致的 `UPM = 1000 / capHeight = 700` 拉丁与数字度量，融合基于 SIL OFL 1.1 开源仿宋（如 [朱雀仿宋 Zhuque Fangsong](https://github.com/TrionesType/zhuque)）按国标 GB/T 14691 窄化（宽/高比约 `0.7`）的长仿宋汉字，实现从纯西文底包到国标长仿宋混合包的无缝按需升级、零版面位移。

## 从源码构建

需要 Python `>= 3.10`：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install fonttools skia-pathops brotli pillow
python -m src.build
```

构建脚本会在 `dist/` 生成 `.ttf` / `.otf` / `.woff2`，自动校验 `UPM`、`sCapHeight`、`sxHeight`、`H` 上下界、等宽数字步进以及 TTF 顺时针 / OTF 逆时针轮廓绕向，并在 `docs/` 输出高清样张。

## 开源许可

Copyright (c) 2026 IsoPen Project Authors.

本项目采用 **SIL Open Font License 1.1（OFL-1.1）** 开源（详见 [`LICENSE`](LICENSE)），且**未声明保留字体名（No Reserved Font Name）**，方便 CAD 软件、Web 应用与下游发行版在遵循 OFL 1.1 的前提下自由嵌入、裁剪子集或二次扩展。
