# ISOpen

[![License: OFL 1.1](https://img.shields.io/badge/License-SIL_OFL_1.1-blue.svg)](LICENSE)
[![Standard: ISO 3098 Type B](https://img.shields.io/badge/Standard-ISO_3098_Type_B-0f766e.svg)](#核心度量)
[![Release](https://img.shields.io/github/v/release/cndyx/isopen)](https://github.com/cndyx/isopen/releases)

[English](README.md) | 简体中文

一套 **100% 净室开发、SIL OFL 1.1 开源许可**的参数化 **ISO 3098-1:2015 / ISO 3098-2:2000 Type B** 工程制图字体家族，适用于 SolidCraft、FreeCAD、KiCad、SolidWorks、AutoCAD 以及 PDF/SVG/DXF 与 Web/WASM 工程图渲染，提供度量完全一致的两个分级版本：

1. **`ISOpen`（西文与符号底包 — 219 字形，`32.3 KB` TTF / `11.7 KB` WOFF2）**：纯 ISO 3098 Type B 拉丁字母、等宽表格数字 `0–9`、希腊字母、欧标拉丁、孔标注（`⌀ Ø ⌴ ⌵ ↧`）、ISO 1101 形位公差与带圈修饰符（`Ⓔ–Ⓤ`），含正体与真·等宽 15° 斜体。
2. **`ISOpen GB`（`ISOpen 国标长仿宋` — 11,764 字形，GB/T 14691 混合包）**：保留与 `ISOpen` 100% 一致的西文/数字/工程符号，融合基于 SIL OFL 1.1 [朱雀仿宋（Zhuque Fangsong）](https://github.com/TrionesType/zhuque) 经 **GB/T 14691 精确长仿宋比例窄化（$1/\sqrt{2} \approx 0.707$）**、Skia 布尔并集补粗与单元格水平居中处理的 11,545 个汉字与全角标点。正体为直体西文 + 直体汉字；斜体为 75° 斜体西文 + 直体汉字（完全符合国标混排习惯）。

![ISOpen CAD Specimen](docs/specimen_cad.png)

![ISOpen GB Specimen](docs/specimen_gb.png)

## 特性

- **严格回归 ISO 3098-1:2015 / ISO 3098-2:2000 网格（`v0.2.0`）**：零过冲（`OV = 0`），按标准原图逐字重构全部高频数字与字母（`0` 连续椭圆、`1` 精短斜笔、`5` 上横内收 `0.5d`、`E/F` 中横齐平 `gy=5.0` 且 `F` 两横等长 `5d`、`P/R` 完整半圆字肚、`S/s` 扁顶扁底、`⌀` 外径升至 `7.0d` 配 `73°` 斜线），并将 **0 接缝检查**与**等宽数字绝对对称检查**固化为构建门禁。
- **净室开源（`SIL OFL 1.1`，无保留字体名）**：零商业轮廓、零 GPL/LGPL 代码，可自由嵌入和子集化（`ISOpen GB` 第三方 OFL 声明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)）。
- **真·等宽 15° 斜体（中线支点防碰撞）**：骨架中线围绕大写字高中点 `y = 350` 错切后再等宽扩边，既保证 $d = 0.1h$ 针管笔等宽，又彻底消除斜体数字/字母向右侵入直体汉字的问题。
- **西文底包到国标长仿宋零位移升级**：`ISOpen` 与 `ISOpen GB` 共享完全相同的 `UPM = 1000`、`sCapHeight = 700`、`sxHeight = 490` 及全部西文/数字/符号步进宽，切换字体不导致任何标注跑位。

## 下载

前往 [**GitHub Releases**](https://github.com/cndyx/isopen/releases) 下载对应版本的完整压缩包：

- **`ISOpen-v0.2.0.zip`** — 轻量 ISO 3098 底包（`.ttf`、`.otf`、`.woff2`），也可直接在 [`dist/`](dist/) 单独获取：
  - 桌面 CAD / PDF：[`ISOpen-Regular.ttf`](dist/ISOpen-Regular.ttf) · [`ISOpen-Italic.ttf`](dist/ISOpen-Italic.ttf)
  - OpenType CFF：[`ISOpen-Regular.otf`](dist/ISOpen-Regular.otf) · [`ISOpen-Italic.otf`](dist/ISOpen-Italic.otf)
  - Web / WASM：[`ISOpen-Regular.woff2`](dist/ISOpen-Regular.woff2) · [`ISOpen-Italic.woff2`](dist/ISOpen-Italic.woff2)
- **`ISOpenGB-v0.2.0.zip`** — 完整 GB/T 14691 国标长仿宋混合包（`ISOpenGB-Regular/Italic` `.ttf` 与 `.woff2`，11,764 字形；通过 GitHub Releases 分发以保持仓库轻量）。

## 核心度量

| 参数 | ISO 3098 比例 | 字体单位（`UPM = 1000`） | `h = 3.5 mm` 实测 |
| :--- | :---: | :---: | :---: |
| 名义字高 $h$（`sCapHeight`） | $10d$ | `700` | `3.50 mm` |
| 等宽笔画 $d$（圆头圆角） | $1d$ | `70` | `0.35 mm` |
| 小写 x 字高 $c_1$ / 下伸部 $c_2$ | $7d$ / $3d$ | `490` / `210` | `2.45` / `1.05 mm` |
| 等宽数字 `0–9` / 字距 $a$ / 词距 $e$ | $7d$ / $2d$ / $6d$ | `490` / `140` / `420` | `2.45` / `0.70` / `2.10 mm` |
| 斜体倾角（支点 `y = 350`） | $15^\circ$ | `-15.0°` | 等宽 `0.35 mm` |
| `ISOpen GB` 汉字中位墨框 / 步进 | $1/\sqrt{2}$ (`0.707`) | `516 × 729` / `adv 619` | GB/T 14691 长仿宋 |

<details>
<summary>基础包完整字形一览表（219 个字形）</summary>

![ISOpen Glyph Contact Sheet](docs/specimen_grid.png)

</details>

## 路线图

- **`v0.2.0`（当前）**：严格对齐 ISO 3098-1:2015 / ISO 3098-2:2000 完成全部高频数字与大小写字母（`0–9`、`A–Z`、`a–z`、`⌀`、`:`）逐字重构，并首次发布 **`ISOpen GB`** 国标长仿宋混合包。
- **`v0.2.x`（下一阶段）**：按最新 ISO 3098-2/3 与 ISO 7083:2021 / ISO 3040:2016 逐字精修标点（`? $ © ;` 与圆点统一）、希腊字母（`γ ε μ`）及孔标注/形位公差符号（`⌭ ⌵ ⏥ ∥ ↗ ⌰ ⌲ ⌳`）。
- **`v0.3.x`（规划中）**：补充西里尔字母（GOST 2.304）及扩展工程符号。

## 从源码构建

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m pytest -q

# 1) 构建 ISOpen 底包（约 1 秒）
python -m src.build

# 2) 构建 ISOpen GB 国标长仿宋混合包（需在 third_party/zhuque/ 放置 ZhuqueFangsong-Regular.ttf）
python -m src.build_gb
```

## 开源许可

Copyright (c) 2026 ISOpen Project Authors. 基于 [**SIL Open Font License 1.1**](LICENSE) 许可开源（未声明保留字体名）。`ISOpen GB` 所含第三方 SIL OFL 1.1 声明详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
