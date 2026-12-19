# -*- coding: utf-8 -*-
"""P4 文档双语生成器：README / README-SERIES / 12×SPEC / CONTRIBUTING / DEPLOY / NOTICE / SECURITY / CHANGELOG / CITATION.cff。

全部文档由同一份数据（各级 manifest.json）渲染，中英两版结构、章节与数字一一对等。
产物请勿手工修改：改文档就改本脚本后重新生成。

用法：
  python3 tools/reorg/docs_gen.py           # 重新生成全部文档
  python3 tools/reorg/docs_gen.py --check   # 只校验产物是否与生成器一致（CI 用），不一致时退出码 1
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"

REPO_URL = "https://github.com/ZengZichao/SciGlyph"
SITE_URL = "https://zengzichao.github.io/SciGlyph/"
RELEASE_DATE = "2026-12-16"
EXPECTED_TOTAL = 2830

CATS = [
    ("01", "cells-microbes", "细胞与微生物形态结构", "Cells & Microbes: Morphology and Structure"),
    ("02", "genetics-omics", "遗传信息与组学", "Genetics & Omics"),
    ("03", "metabolism-phenotype", "代谢与生理表型", "Metabolism & Physiological Phenotype"),
    ("04", "phylogeny-evolution", "系统发育与进化", "Phylogeny & Evolution"),
    ("05", "ecology-biotech", "生态·生境与应用", "Ecology, Habitats & Applications"),
    ("06", "lab-methods", "实验方法与流程", "Lab Methods & Workflows"),
    ("07", "glassware-consumables", "器皿·耗材与通用器材", "Glassware, Consumables & General Labware"),
    ("08", "instruments-apparatus", "仪器与装置", "Instruments & Apparatus"),
    ("09", "safety-signage", "安全·防护与标识", "Safety & Signage"),
    ("10", "figure-elements", "图版构件", "Figure Elements"),
    ("11", "diagrams-charts", "图示语法·流程与图表", "Diagrams, Flows & Charts"),
    ("12", "icons-ui", "通用图标与 UI", "Icons & UI"),
]

SERIES = [
    ("classic", "经典科研插画", "简洁线稿+低饱和平涂，面向教材与综述正文。",
     "Classic scientific illustration", "Clean line work with flat low-saturation fills, for textbooks and review figures."),
    ("atlas", "微生物图谱", "图谱级细节：标注引线、比例尺、色盲安全语义色。",
     "Microbe atlas", "Atlas-level detail: leader-line labels, scale bars, color-blind-safe semantic colors."),
    ("icon24", "24×24 线性图标", "统一网格与线宽，适合界面与图例小尺寸复用。",
     "24×24 line icons", "Uniform grid and stroke, ideal for UI and small in-figure use."),
    ("primitives", "科研通用图元", "跨学科通用构件：箭头、图表骨架、电路与流程符号。",
     "General scientific primitives", "Cross-discipline building blocks: arrows, chart skeletons, circuit and flow symbols."),
    ("labflow", "实验室流程与设备", "设备框图、流程节点与安全标识，强调流程走向可读性。",
     "Lab workflow & equipment", "Equipment block diagrams, workflow nodes and safety signage with readable flow direction."),
]

FORMATS = [
    ("illustration", "插画", "Illustration"),
    ("diagram", "示意图表", "Diagram / chart"),
    ("icon", "图标（currentColor 可换肤）", "Icon (currentColor, re-tintable)"),
]

SERIES_KEYS = [s[0] for s in SERIES]
FORMAT_KEYS = [f[0] for f in FORMATS]
SERIES_NAME_ZH = {s[0]: s[1] for s in SERIES}
SERIES_NAME_EN = {s[0]: s[3] for s in SERIES}
FORMAT_NAME_ZH = {f[0]: f[1] for f in FORMATS}
FORMAT_NAME_EN = {f[0]: f[2] for f in FORMATS}

# --------------------------------------------------------------------------- 数据

def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def cat_rows():
    """各大类的磁盘实计数（不含 .en.svg），与顶层 manifest 的分类顺序一致。"""
    top = load_json(ASSETS / "manifest.json")
    rows, total = [], 0
    for c in top["categories"]:
        n = len([p for p in (ASSETS / c["id"]).rglob("*.svg") if not p.name.endswith(".en.svg")])
        total += n
        rows.append((c["id"], n, c["name_zh"], c["name_en"]))
    assert total == EXPECTED_TOTAL, f"素材总数 {total} != {EXPECTED_TOTAL}"
    return rows, total


def en_total():
    return sum(1 for p in ASSETS.rglob("*.svg") if p.name.endswith(".en.svg"))


def subdirs_of(dirname):
    cm = load_json(ASSETS / dirname / "manifest.json")
    return [(s["id"], s["name_zh"], s["name_en"], s["count"]) for s in cm["subdirs"]]


def dimension_counts():
    """返回 (全库 series 计数, 全库 format 计数, 每类 {id: (series, format)})。"""
    ser, fmt, per_cat = Counter(), Counter(), {}
    for cat in load_json(ASSETS / "manifest.json")["categories"]:
        cs, cf = Counter(), Counter()
        for s in cat["subdirs"]:
            sm = load_json(ASSETS / cat["id"] / s["id"] / "manifest.json")
            for it in sm["items"]:
                cs[it["series"]] += 1
                cf[it["format"]] += 1
        ser.update(cs)
        fmt.update(cf)
        per_cat[cat["id"]] = (cs, cf)
    return ser, fmt, per_cat


PUBLISH_FILES = [
    "LICENSE", "LICENSE.md", "LICENSE-ASSETS", "NOTICE", "NOTICE.en.md", "CITATION.cff",
    "README.md", "README.en.md", "README-SERIES.md", "README-SERIES.en.md",
    "CONTRIBUTING.md", "CONTRIBUTING.en.md", "DEPLOY.md", "DEPLOY.en.md",
    "SECURITY.md", "SECURITY.en.md", "CHANGELOG.md", "CHANGELOG.en.md",
]


def publish_stats():
    """与 tools/build_site.py 的装配口径一致：index.html + assets/（含 SPEC）+ preview/ + 顶层文档。"""
    svgs = list(ASSETS.rglob("*.svg"))
    total = (ROOT / "index.html").stat().st_size
    for p in ASSETS.rglob("*"):
        if p.is_file():
            total += p.stat().st_size
    for p in (ROOT / "preview").rglob("*"):
        if p.is_file():
            total += p.stat().st_size
    for name in PUBLISH_FILES:
        f = ROOT / name
        if f.exists():
            total += f.stat().st_size
    avg_kb = sum(p.stat().st_size for p in svgs) / len(svgs) / 1024
    return total / 1048576, avg_kb, len(svgs)


def repo_size_mb():
    """分支部署实际发布的整仓体积（按 4 KB 块估算，排除 .git、本地依赖与可重建产物）。"""
    skip = {".git", "node_modules", "site", "qa", "__pycache__", ".uploads"}
    total = 0
    for p in ROOT.rglob("*"):
        if p.is_file() and not (set(p.parts) & skip):
            size = p.stat().st_size
            total += -(-size // 4096) * 4096
    return total / 1048576


def pct(n, total):
    if not total or not n:
        return "0%"
    return f"{n / total * 100:.1f}%"


def short_en(name):
    return name.split(":")[0]


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return out


# --------------------------------------------------------------------------- 公共块

def lang_switch(en_file, is_zh):
    if is_zh:
        return f"> 语言：中文 · [English]({en_file})"
    return f"> Language: English · [中文]({en_file.replace('.en.md', '.md')})"


def related_docs(up, is_zh):
    if is_zh:
        spec = "各学科大类 SPEC：`assets/01..12-*/SPEC.md` 与 `SPEC.en.md`" if not up \
            else "各学科大类 SPEC：与本文同目录的 `SPEC.md` / `SPEC.en.md`"
        return [
            "## 相关文档", "",
            f"- [README.md]({up}README.md) / [README.en.md]({up}README.en.md) — 总览、快速开始与 12 大类统计",
            f"- [README-SERIES.md]({up}README-SERIES.md) / [README-SERIES.en.md]({up}README-SERIES.en.md) — 五个画风系列与三种形态",
            f"- {spec}",
            f"- [CONTRIBUTING.md]({up}CONTRIBUTING.md) / [CONTRIBUTING.en.md]({up}CONTRIBUTING.en.md) — 命名、SVG 硬性要求与质检闸门",
            f"- [DEPLOY.md]({up}DEPLOY.md) / [DEPLOY.en.md]({up}DEPLOY.en.md) — GitHub Pages 部署与发布后自检",
            f"- [SECURITY.md]({up}SECURITY.md) / [SECURITY.en.md]({up}SECURITY.en.md) — 漏洞私密报告渠道",
            f"- [CHANGELOG.md]({up}CHANGELOG.md) / [CHANGELOG.en.md]({up}CHANGELOG.en.md) — 按日期的变更记录",
            f"- [CITATION.cff]({up}CITATION.cff) — 引用元数据；[NOTICE]({up}NOTICE) / [NOTICE.en.md]({up}NOTICE.en.md) — 许可与 AI 生成声明",
            "",
        ]
    spec = "Per-category SPEC: `assets/01..12-*/SPEC.md` and `SPEC.en.md`" if not up \
        else "Per-category SPEC: `SPEC.md` / `SPEC.en.md` in the same folder"
    return [
        "## Related documents", "",
        f"- [README.en.md]({up}README.en.md) / [README.md]({up}README.md) — overview, quick start and the 12-category table",
        f"- [README-SERIES.en.md]({up}README-SERIES.en.md) / [README-SERIES.md]({up}README-SERIES.md) — the five visual series and three formats",
        f"- {spec}",
        f"- [CONTRIBUTING.en.md]({up}CONTRIBUTING.en.md) / [CONTRIBUTING.md]({up}CONTRIBUTING.md) — naming, hard SVG rules and quality gates",
        f"- [DEPLOY.en.md]({up}DEPLOY.en.md) / [DEPLOY.md]({up}DEPLOY.md) — GitHub Pages deployment and post-publish checks",
        f"- [SECURITY.en.md]({up}SECURITY.en.md) / [SECURITY.md]({up}SECURITY.md) — private vulnerability reporting",
        f"- [CHANGELOG.en.md]({up}CHANGELOG.en.md) / [CHANGELOG.md]({up}CHANGELOG.md) — date-based change log",
        f"- [CITATION.cff]({up}CITATION.cff) — citation metadata; [NOTICE.en.md]({up}NOTICE.en.md) / [NOTICE]({up}NOTICE) — licensing and AI notice",
        "",
    ]


# --------------------------------------------------------------------------- README

def build_readme(rows, total, fmt, en_n):
    zh = []
    zh.append("# SciGlyph · 科研绘图 SVG 素材库\n")
    zh.append(f"**一套可直接用于论文配图的科研 SVG 素材库。** 收录 **{total} 个主素材**，按 12 个学科大类组织，"
              f"覆盖插画、示意图表与图标三种形态；另有 {en_n} 个 `.en.svg` 英文文本变体。"
              "全部为纯静态 SVG，零依赖即可离线浏览。\n")
    zh.append("> ⚠️ **AI 生成声明**：本库全部素材由 AI（大模型）辅助生成，并经人工审查与程序化质检；"
              "虽经逐文件校核，仍可能存在科学性或事实性误差。**正式使用（尤其是论文发表）前，"
              "请对照权威文献与官方标准自行核实图中信息的准确性。**\n")
    zh.append("## 目录\n")
    zh.append("- [快速开始](#快速开始)")
    zh.append("- [预览](#预览)")
    zh.append("- [12 个学科大类](#12-个学科大类)")
    zh.append("- [素材约定](#素材约定)")
    zh.append("- [质检与构建](#质检与构建)")
    zh.append("- [目录结构](#目录结构)")
    zh.append("- [文档与许可](#文档与许可)\n")
    zh.append("## 快速开始\n")
    zh.append("1. **浏览画廊**：双击根目录 `index.html`，即可离线搜索，按学科、画风系列与形态过滤，并切换中英文与亮暗主题。")
    zh.append("2. **取用素材**：在 `assets/` 下找到目标 SVG，直接拖入 Illustrator、Inkscape、Figma 或 Office；图标类使用 `currentColor`，可随文字颜色换肤。")
    zh.append("3. **提交校验**：新增或修改素材后运行 `python3 tools/check_repo.py`，结构、命名、许可与渲染问题会被一次性拦下。\n")
    zh.append("## 预览\n")
    zh.append("![全库总览](preview/sciglyph-overview.png)\n")
    zh.append("*全库总览：12 个学科大类的素材分布。*\n")
    zh.append("![五个画风系列](preview/sciglyph-series.png)\n")
    zh.append("*五个画风系列：classic / atlas / icon24 / primitives / labflow。*\n")
    zh.append("![器皿·仪器·安全](preview/sciglyph-lab.png)\n")
    zh.append("*器皿、仪器与安全标识。*\n")
    zh.append("![图版构件·图表·图标](preview/sciglyph-figures.png)\n")
    zh.append("*图版构件、图表与图标。*\n")
    zh.append("## 12 个学科大类\n")
    zh.append("| 编号 | 大类 | 素材数 |")
    zh.append("|---|---|---|")
    for cid, n, zhen, en in rows:
        zh.append(f"| {cid} | {zhen}（{en}） | {n} |")
    zh.append(f"| | **合计** | **{total}** |\n")
    zh.append(f"形态分布：插画 {fmt['illustration']} · 示意图表 {fmt['diagram']} · 图标 {fmt['icon']}。\n")
    zh.append("## 素材约定\n")
    zh.append("- **命名**：中文原图 `NNN-slug.svg`，英文变体为同名加 `.en.svg`；三位序号连续，slug 全库唯一、纯 ASCII 小写 kebab-case。")
    zh.append("- **双语**：含中文渲染文本的素材均提供 `.en.svg` 英文版。")
    zh.append("- **构成**：零脚本、零外链、零内嵌位图；颜色一律字面 hex；中文版字体链含 CJK 回退族。")
    zh.append("- **许可元数据**：每个文件内嵌 `data-license=\"CC-BY-4.0\" data-copyright=\"ZengZichao\"`；manifest 每条含 license / license_uri / attribution。")
    zh.append("- **索引**：`assets/manifest.json` 为全库索引，列出分类、子目录、计数、series/format 与许可信息。\n")
    zh.append("## 质检与构建\n")
    zh.append("| 命令 | 作用 |")
    zh.append("|---|---|")
    zh.append("| `python3 tools/check_repo.py` | 素材总闸门：结构、命名、manifest、SVG 安全、许可、字体链、字号下限、标签零重叠、文字出画、可渲染性、安全标志对称、zh-en 配对 |")
    zh.append("| `python3 tools/check_site.py` | 画廊一致性：`index.html` 内联数据与 `assets/`、manifest 一一对应，且页面自包含 |")
    zh.append("| `python3 tools/reorg/docs_gen.py` | 统一生成全部文档（README / README-SERIES / 12×SPEC / CONTRIBUTING / DEPLOY / NOTICE / SECURITY / CHANGELOG / CITATION）；产物请勿手工修改 |")
    zh.append("")
    zh.append("> 渲染预览图还需安装 `requirements-dev.txt` 中的依赖（cairosvg、Pillow），然后运行 "
              "`npm run previews`（`tools/optional/` 下的可选工具）；画廊交互测试需 Node ≥ 18 与 jsdom。\n")
    zh.append("## 目录结构\n")
    zh.append("```")
    zh.append("SciGlyph/")
    zh.append("├── index.html               # 单文件画廊（搜索/过滤/中英切换/亮暗主题）")
    zh.append("├── assets/                  # 12 个学科大类")
    zh.append("│   ├── manifest.json        # 全库索引（分类、计数、series/format、许可）")
    zh.append("│   └── 01..12-*/            # 每类：manifest.json + SPEC.md/.en.md + 子目录素材")
    zh.append("├── preview/                 # 整合预览图（sciglyph-*.png）")
    zh.append("├── tools/                   # 质检、构建与文档生成")
    zh.append("│   ├── check_repo.py        # 素材总闸门")
    zh.append("│   ├── check_site.py        # 画廊与素材一致性")
    zh.append("│   ├── optional/            # 可选渲染工具（缩略图与预览图重建）")
    zh.append("│   └── reorg/               # 画廊与文档生成工具")
    zh.append("├── README.md / README.en.md / README-SERIES.md / README-SERIES.en.md")
    zh.append("├── CONTRIBUTING.md / CONTRIBUTING.en.md / DEPLOY.md / DEPLOY.en.md")
    zh.append("├── SECURITY.md / SECURITY.en.md / CHANGELOG.md / CHANGELOG.en.md")
    zh.append("├── CITATION.cff / NOTICE / NOTICE.en.md")
    zh.append("└── LICENSE (MIT) / LICENSE-ASSETS (CC BY 4.0) / LICENSE.md (许可总纲)")
    zh.append("```\n")
    zh.append("## 文档与许可\n")
    zh.append("| 文档 | 内容 |")
    zh.append("|---|---|")
    zh.append("| [README.md](README.md) / [README.en.md](README.en.md) | 总览、快速开始与全库统计（本页） |")
    zh.append("| [README-SERIES.md](README-SERIES.md) / [README-SERIES.en.md](README-SERIES.en.md) | 五个画风系列、三种形态的定义与分布 |")
    zh.append(f"| [assets/{rows[0][0]}/SPEC.md](assets/{rows[0][0]}/SPEC.md) 等 12 份 / `SPEC.en.md` | 各学科大类的子目录构成、画风与形态分布、科学口径 |")
    zh.append("| [CONTRIBUTING.md](CONTRIBUTING.md) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md) | 环境、命名规范、SVG 硬性要求与质检闸门 |")
    zh.append("| [DEPLOY.md](DEPLOY.md) / [DEPLOY.en.md](DEPLOY.en.md) | GitHub Pages 部署、发布前自检与容量限制 |")
    zh.append("| [SECURITY.md](SECURITY.md) / [SECURITY.en.md](SECURITY.en.md) | 漏洞私密报告渠道与处理流程 |")
    zh.append("| [CHANGELOG.md](CHANGELOG.md) / [CHANGELOG.en.md](CHANGELOG.en.md) | 按日期记录的主要变更 |")
    zh.append("| [CITATION.cff](CITATION.cff) | 机器可读引用元数据（GitHub 侧栏可直接引用） |")
    zh.append("| [NOTICE](NOTICE) / [NOTICE.en.md](NOTICE.en.md) | 许可归属、署名方式、AI 生成与安全标志声明 |")
    zh.append("| [LICENSE.md](LICENSE.md) · [LICENSE](LICENSE) · [LICENSE-ASSETS](LICENSE-ASSETS) | 许可总纲、MIT 全文、CC BY 4.0 全文 |")
    zh.append("")
    zh.append("以上文档均由 `python3 tools/reorg/docs_gen.py` 生成，中英文同源；请勿手工修改产物。")
    readme_zh = "\n".join(zh) + "\n"

    en = []
    en.append("# SciGlyph — Scientific Illustration SVG Library\n")
    en.append(f"**A scientific SVG asset library ready for publication figures.** "
              f"{total} base assets organized into 12 discipline categories, covering three formats "
              f"(illustration / diagram / icon), plus {en_n} `.en.svg` English-text variants. "
              "Pure static SVG — browse offline with zero dependencies.\n")
    en.append("> ⚠️ **AI-generated notice**: every asset in this library was generated with the assistance of AI models, "
              "followed by human review and automated QA checks. Errors may still remain — **before formal use "
              "(especially publication), verify the scientific accuracy of each figure against authoritative sources.**\n")
    en.append("## Contents\n")
    en.append("- [Quick start](#quick-start)")
    en.append("- [Preview](#preview)")
    en.append("- [12 categories](#12-categories)")
    en.append("- [Conventions](#conventions)")
    en.append("- [Quality & build](#quality--build)")
    en.append("- [Layout](#layout)")
    en.append("- [Docs & license](#docs--license)\n")
    en.append("## Quick start\n")
    en.append("1. **Browse**: open `index.html` from the repo root — search, filter by category/series/format, and switch zh/en and light/dark, all offline.")
    en.append("2. **Use an asset**: drop any SVG from `assets/` into Illustrator, Inkscape, Figma or Office. Icons use `currentColor`, so they re-tint with the surrounding text.")
    en.append("3. **Validate**: after adding or editing assets, run `python3 tools/check_repo.py` — structure, naming, licensing and rendering issues are caught in one pass.\n")
    en.append("## Preview\n")
    en.append("![Overview](preview/sciglyph-overview.png)\n")
    en.append("*Overview: asset distribution across the 12 categories.*\n")
    en.append("![Five visual series](preview/sciglyph-series.png)\n")
    en.append("*Five visual series: classic / atlas / icon24 / primitives / labflow.*\n")
    en.append("![Glassware, instruments and safety](preview/sciglyph-lab.png)\n")
    en.append("*Glassware, instruments and safety signage.*\n")
    en.append("![Figure elements, charts and icons](preview/sciglyph-figures.png)\n")
    en.append("*Figure elements, charts and icons.*\n")
    en.append("## 12 categories\n")
    en.append("| ID | Category | Assets |")
    en.append("|---|---|---|")
    for cid, n, zhen, en_name in rows:
        en.append(f"| {cid} | {en_name} | {n} |")
    en.append(f"| | **Total** | **{total}** |\n")
    en.append(f"Format mix: illustration {fmt['illustration']} · diagram {fmt['diagram']} · icon {fmt['icon']}.\n")
    en.append("## Conventions\n")
    en.append("- **Naming**: Chinese originals use `NNN-slug.svg`; English variants add `.en.svg` to the same stem. Numbers are sequential; slugs are globally unique lowercase ASCII kebab-case.")
    en.append("- **Bilingual**: every asset with rendered Chinese text ships with an `.en.svg` variant.")
    en.append("- **Markup**: no scripts, no external references, no embedded bitmaps; literal hex colors; Chinese text uses a CJK-fallback font stack.")
    en.append("- **License metadata**: each file embeds `data-license=\"CC-BY-4.0\" data-copyright=\"ZengZichao\"`; every manifest entry includes license / license_uri / attribution.")
    en.append("- **Index**: `assets/manifest.json` is the library index, listing categories, subfolders, counts, series/format and licensing.\n")
    en.append("## Quality & build\n")
    en.append("| Command | Purpose |")
    en.append("|---|---|")
    en.append("| `python3 tools/check_repo.py` | Asset gate: structure, naming, manifest, SVG safety, licensing, font stacks, minimum type size, zero label overlap, no text overflow, renderability, safety-symbol symmetry, zh/en pairing |")
    en.append("| `python3 tools/check_site.py` | Gallery consistency: inline data in `index.html` matches `assets/` and manifests one-to-one, and the page is self-contained |")
    en.append("| `python3 tools/reorg/docs_gen.py` | Generate all documentation (README / README-SERIES / 12×SPEC / CONTRIBUTING / DEPLOY / NOTICE / SECURITY / CHANGELOG / CITATION); do not edit the output by hand |")
    en.append("")
    en.append("> Rendering previews additionally needs the packages in `requirements-dev.txt` (cairosvg, Pillow), then run "
              "`npm run previews` (optional tools under `tools/optional/`); gallery interaction tests need Node ≥ 18 and jsdom.\n")
    en.append("## Layout\n")
    en.append("```")
    en.append("SciGlyph/")
    en.append("├── index.html               # single-file gallery (search/filter/zh-en/light-dark)")
    en.append("├── assets/                  # 12 discipline categories")
    en.append("│   ├── manifest.json        # library index (categories, counts, series/format, licensing)")
    en.append("│   └── 01..12-*/            # per category: manifest.json + SPEC.md/.en.md + subfolder assets")
    en.append("├── preview/                 # consolidated preview images (sciglyph-*.png)")
    en.append("├── tools/                   # QA, build and docs generation")
    en.append("│   ├── check_repo.py        # asset gate")
    en.append("│   ├── check_site.py        # gallery/asset consistency")
    en.append("│   ├── optional/            # optional rendering tools (thumbnails and previews)")
    en.append("│   └── reorg/               # gallery and docs generation tools")
    en.append("├── README.md / README.en.md / README-SERIES.md / README-SERIES.en.md")
    en.append("├── CONTRIBUTING.md / CONTRIBUTING.en.md / DEPLOY.md / DEPLOY.en.md")
    en.append("├── SECURITY.md / SECURITY.en.md / CHANGELOG.md / CHANGELOG.en.md")
    en.append("├── CITATION.cff / NOTICE / NOTICE.en.md")
    en.append("└── LICENSE (MIT) / LICENSE-ASSETS (CC BY 4.0) / LICENSE.md (license overview)")
    en.append("```\n")
    en.append("## Docs & license\n")
    en.append("| Document | Scope |")
    en.append("|---|---|")
    en.append("| [README.en.md](README.en.md) / [README.md](README.md) | Overview, quick start and library-wide statistics (this page) |")
    en.append("| [README-SERIES.en.md](README-SERIES.en.md) / [README-SERIES.md](README-SERIES.md) | Definitions and distribution of the five visual series and three formats |")
    en.append(f"| [assets/{rows[0][0]}/SPEC.en.md](assets/{rows[0][0]}/SPEC.en.md) (12 files) / `SPEC.md` | Per-category subfolders, series/format distribution and scientific conventions |")
    en.append("| [CONTRIBUTING.en.md](CONTRIBUTING.en.md) / [CONTRIBUTING.md](CONTRIBUTING.md) | Environment, naming rules, hard SVG requirements and quality gates |")
    en.append("| [DEPLOY.en.md](DEPLOY.en.md) / [DEPLOY.md](DEPLOY.md) | GitHub Pages deployment, pre-publish checks and size limits |")
    en.append("| [SECURITY.en.md](SECURITY.en.md) / [SECURITY.md](SECURITY.md) | Private vulnerability reporting channel and process |")
    en.append("| [CHANGELOG.en.md](CHANGELOG.en.md) / [CHANGELOG.md](CHANGELOG.md) | Date-based record of notable changes |")
    en.append("| [CITATION.cff](CITATION.cff) | Machine-readable citation metadata (GitHub sidebar citation) |")
    en.append("| [NOTICE.en.md](NOTICE.en.md) / [NOTICE](NOTICE) | Licensing, attribution, AI-generated notice and safety-signage disclaimer |")
    en.append("| [LICENSE.md](LICENSE.md) · [LICENSE](LICENSE) · [LICENSE-ASSETS](LICENSE-ASSETS) | License overview, full MIT text, full CC BY 4.0 text |")
    en.append("")
    en.append("All documents above are generated by `python3 tools/reorg/docs_gen.py` from the same data; do not edit the output by hand.")
    readme_en = "\n".join(en) + "\n"
    return readme_zh, readme_en


# --------------------------------------------------------------------------- README-SERIES

def build_series(rows, ser, fmt, total, per_cat):
    sz = ["# 五个画风系列\n"]
    sz.append("**每个素材在 manifest 中都带 `series`（画风）与 `format`（形态）两个字段，画廊可分别过滤。** "
              "本页给出五个系列的定位、全库分布与选用建议。\n")
    sz.append(lang_switch("README-SERIES.en.md", True) + "\n")
    sz.append("## 目录\n")
    sz.append("- [画风系列一览](#画风系列一览)")
    sz.append("- [系列与大类的交叉分布](#系列与大类的交叉分布)")
    sz.append("- [三种形态](#三种形态)")
    sz.append("- [如何选择](#如何选择)")
    sz.append("- [字段与闸门](#字段与闸门)")
    sz.append("- [相关文档](#相关文档)\n")
    sz.append("## 画风系列一览\n")
    sz += md_table(["series", "名称", "定位", "素材数", "占比"],
                   [[f"`{k}`", zn, zd, ser[k], pct(ser[k], total)] for k, zn, zd, _en, _ed in SERIES])
    sz.append("")
    sz.append("## 系列与大类的交叉分布\n")
    matrix = []
    for cid, n, zhen, _en in rows:
        cs, _cf = per_cat[cid]
        cells = [f"[{cid[:2]} {zhen}](assets/{cid}/SPEC.md)"] + [cs[k] for k in SERIES_KEYS] + [n]
        matrix.append(cells)
    matrix.append(["**合计**"] + [ser[k] for k in SERIES_KEYS] + [f"**{total}**"])
    sz += md_table(["大类"] + SERIES_KEYS + ["合计"], matrix)
    sz.append("")
    sz.append("## 三种形态\n")
    sz += md_table(["format", "含义", "素材数", "占比"],
                   [[f"`{k}`", zn, fmt[k], pct(fmt[k], total)] for k, zn, _en in FORMATS])
    sz.append("")
    sz.append("## 如何选择\n")
    sz.append("- **教材 / 综述正文** → `classic`：线稿干净、平涂低饱和，缩放与黑白打印都稳定。")
    sz.append("- **物种形态 / 需要标注引线** → `atlas`：带比例尺与引线标注，是全库占比最高的系列。")
    sz.append("- **界面 / 图例 / 小尺寸** → `icon24`：24×24 网格、统一线宽，配 `currentColor` 换肤。")
    sz.append("- **箭头 / 图表骨架 / 电路与流程符号** → `primitives`：跨学科通用构件。")
    sz.append("- **设备框图 / 实验流程 / 安全标识** → `labflow`：强调流程走向与警示语义。")
    sz.append("- 同一面板内不混用画风；插画与图标混排时统一线宽与字号下限（见 [CONTRIBUTING.md](CONTRIBUTING.md)）。\n")
    sz.append("## 字段与闸门\n")
    sz.append("- 图例字段：`assets/manifest.json` 的 `series_legend` 与 `format_legend`；每条素材条目含 `series`、`format`。")
    sz.append(f"- 取值范围：series ∈ {{{', '.join(f'`{k}`' for k in SERIES_KEYS)}}}；format ∈ {{{', '.join(f'`{k}`' for k in FORMAT_KEYS)}}}。")
    sz.append("- `tools/check_repo.py` 会拒绝越界取值；画廊顶部过滤器按这两维筛选，搜索同时匹配中英文名称与 tags。")
    sz.append("")
    sz += related_docs("", True)
    series_zh = "\n".join(sz)

    se = ["# Five visual series\n"]
    se.append("**Every asset carries a `series` (visual style) and a `format` (asset type) field in the manifests, "
              "and the gallery can filter on both.** This page defines the five series, their distribution and when to use each.\n")
    se.append(lang_switch("README-SERIES.en.md", False) + "\n")
    se.append("## Contents\n")
    se.append("- [The five series](#the-five-series)")
    se.append("- [Series by category](#series-by-category)")
    se.append("- [Three formats](#three-formats)")
    se.append("- [How to choose](#how-to-choose)")
    se.append("- [Fields and gates](#fields-and-gates)")
    se.append("- [Related documents](#related-documents)\n")
    se.append("## The five series\n")
    se += md_table(["series", "Name", "Positioning", "Assets", "Share"],
                   [[f"`{k}`", en_, ed, ser[k], pct(ser[k], total)] for k, _zn, _zd, en_, ed in SERIES])
    se.append("")
    se.append("## Series by category\n")
    matrix = []
    for cid, n, _zhen, en_name in rows:
        cs, _cf = per_cat[cid]
        matrix.append([f"[{cid[:2]} {short_en(en_name)}](assets/{cid}/SPEC.en.md)"] + [cs[k] for k in SERIES_KEYS] + [n])
    matrix.append(["**Total**"] + [ser[k] for k in SERIES_KEYS] + [f"**{total}**"])
    se += md_table(["Category"] + SERIES_KEYS + ["Total"], matrix)
    se.append("")
    se.append("## Three formats\n")
    se += md_table(["format", "Meaning", "Assets", "Share"],
                   [[f"`{k}`", en_, fmt[k], pct(fmt[k], total)] for k, _zn, en_ in FORMATS])
    se.append("")
    se.append("## How to choose\n")
    se.append("- **Textbook / review body figures** → `classic`: clean line work and flat low-saturation fills that survive scaling and greyscale printing.")
    se.append("- **Species morphology / leader-line labels** → `atlas`: scale bars and labelled callouts; the largest series in the library.")
    se.append("- **UI / legends / small sizes** → `icon24`: 24×24 grid, uniform stroke, `currentColor` re-tinting.")
    se.append("- **Arrows / chart skeletons / circuit and flow symbols** → `primitives`: cross-discipline building blocks.")
    se.append("- **Equipment diagrams / lab workflows / safety signage** → `labflow`: readable flow direction and warning semantics.")
    se.append("- Do not mix styles inside one panel; when combining illustrations and icons, keep stroke width and minimum type size consistent (see [CONTRIBUTING.en.md](CONTRIBUTING.en.md)).\n")
    se.append("## Fields and gates\n")
    se.append("- Legend fields: `series_legend` and `format_legend` in `assets/manifest.json`; every item entry carries `series` and `format`.")
    se.append(f"- Allowed values: series ∈ {{{', '.join(f'`{k}`' for k in SERIES_KEYS)}}}; format ∈ {{{', '.join(f'`{k}`' for k in FORMAT_KEYS)}}}.")
    se.append("- `tools/check_repo.py` rejects out-of-range values; the gallery filters on both dimensions and searches zh/en names and tags.")
    se.append("")
    se += related_docs("", False)
    series_en = "\n".join(se)
    return series_zh, series_en


# --------------------------------------------------------------------------- SPEC

SPEC_TEXT = {
    "01": ("本类覆盖原核/真核细胞与病毒的形态、结构与排列。子目录按“研究对象”划分：形态与排列、细胞结构、细胞包膜、附属结构与运动、古菌、病毒与噬菌体、真核细胞与细胞器。"
           "科学口径：细菌形态与排列沿用通行教材；古菌门级命名遵循 GTDB；病毒形态为示意级（非电镜比例复刻）。"),
    "02": ("本类覆盖遗传信息及其分析呈现：基因与移动遗传元件、序列图形、群体基因组、比较基因组与泛基因组、分子生态、分子结构、组学数据图。"
           "科学口径：遗传学示意图遵循中心法则与通行机制命名；群体遗传学术语与公式（θ=4Neμ 等）按经典口径。"),
    "03": ("本类覆盖微生物代谢途径与生理表型：代谢（能量代谢、物质循环、耐受机制）与表型（革兰反应、抗酸、溶血、菌落形态、耐药表型等）。"
           "科学口径：途径图按教科书通用画法，电子受体/供体与末端产物标注正确。"),
    "04": ("本类覆盖系统发育与进化：树骨架、树注释、演化过程、命名法规。"
           "科学口径：树形为示意级；节点支持/后验/尺度条等注释件语义明确；命名法规缩写（sp. nov.、comb. nov. 等）符合 ICNP 惯例。"),
    "05": ("本类覆盖微生物生态与生物技术应用：生境（自然环境、人体部位、极端环境）、互作与物质流、生物技术应用。"
           "科学口径：生境图与互作图为概念示意；地质/圈层过程图为教材通用画法。"),
    "06": ("本类覆盖实验方法与流程：培养与生化鉴定、分析流程、组学工作流、镜检与检测技术。"
           "科学口径：操作步骤次序正确，参数标注（温度/时间/离心力）为常见参考值。"),
    "07": ("本类覆盖器皿、耗材与通用器材：玻璃器皿、储存与耗材、支架与工具、通用器材。"
           "科学口径：器皿比例与结构（嘴、刻度、磨口、容积线）符合实验室实物。"),
    "08": ("本类覆盖仪器与装置：分析仪器、生命科学仪器、热学与机械、分离与流控、移液与液体处理、电气器材、监测与传感、通用装置。"
           "科学口径：模块框图的光路/气路/流程走向自洽；仪器外形为示意级。"),
    "09": ("本类覆盖安全、防护与标识：危害警示标志、防护与应急、人员行为、安全标识。"
           "合规口径：GHS 象形图与 ISO 7010 安全标志遵循公开几何定义（生物危害/电离辐射三叶已做旋转对称校验）；禁止类标志红环+斜杠、指令类蓝圆为标准形态。"),
    "10": ("本类覆盖图版构件：比例与尺度参照、图版布局、箭头与连接件、几何与数学、表格与框线、标签与标牌、流程连接符。"
           "用途：论文图版的通用件——比例尺、图例、面板骨架、误差线等。"
           "`geometry-math` 中的纯文本数学符号（049–058：Σ、∫、∂、∇、∞、√、∝、≤ 等）依赖数学字体渲染，"
           "已声明 `Cambria Math / STIX Two Math / DejaVu Serif` 回退链；在缺少这些字体的软件中建议改用轮廓版或先嵌入字体。"),
    "11": ("本类覆盖图示语法、流程与图表：流程图语法、软件图与 UML、图表与绘图、工艺流程与单元操作（P&ID）、物理光路与电路。"
           "合规口径：流程图形状遵循 ANSI/ISO 5807；P&ID 参照 ISA-5.1 公开符号；电路符号为 IEC/ANSI 常用画法。"),
    "12": ("本类覆盖通用图标与 UI：线性图标与彩色点缀图标两套。全部为 24×24 或 48×48 网格，适合界面与图内小尺寸使用。"),
}

SPEC_TEXT_EN = {
    "01": ("Covers morphology, structure and arrangement of prokaryotic/eukaryotic cells and viruses. Subfolders follow the object of study: morphology & arrangement, cell structures, cell envelope, appendages & motility, archaea, viruses & phages, eukaryotic cells & organelles. "
           "Scientific conventions: bacterial morphology/arrangement follows standard textbooks; archaeal phylum names follow GTDB; virus shapes are schematic rather than EM-faithful."),
    "02": ("Covers genetic information and its analysis: genes & MGE, sequence graphics, population genomics, comparative & pan-genomics, molecular ecology, molecular structures, omics charts. "
           "Scientific conventions: mechanisms follow the central dogma and standard genetics nomenclature; population-genetics terms and formulas (θ = 4Neμ) follow classic usage."),
    "03": ("Covers microbial metabolism and physiological phenotype: metabolism (energy, element cycling, stress tolerance) and phenotype (Gram reaction, acid-fastness, hemolysis, colony morphology, resistance). "
           "Scientific conventions: pathways follow textbook conventions; electron donors/acceptors and end products are labeled correctly."),
    "04": ("Covers phylogeny and evolution: tree skeletons, tree annotation, evolutionary process, nomenclature. "
           "Scientific conventions: trees are schematic; support/posterior/scale-bar annotations carry explicit semantics; nomenclature abbreviations (sp. nov., comb. nov., …) follow ICNP usage."),
    "05": ("Covers microbial ecology and biotech applications: habitats (natural environments, body sites, extreme environments), interactions & matter flow, biotech applications. "
           "Scientific conventions: habitat and interaction art is conceptual; geosphere/cycle diagrams follow textbook depictions."),
    "06": ("Covers lab methods and workflows: culture & biochemical tests, analysis pipelines, omics workflows, microscopy & detection. "
           "Scientific conventions: step order is correct; parameter labels (temperature/time/g-force) are common reference values."),
    "07": ("Covers glassware, consumables and general labware: glassware, storage & consumables, hardware & tools, general labware. "
           "Scientific conventions: proportions and details (spouts, graduations, stoppers, graduation marks) match real labware."),
    "08": ("Covers instruments and apparatus: analytical, life-science, thermal & mechanical, separation & fluidics, liquid handling, electrical equipment, monitoring & sensors, general apparatus. "
           "Scientific conventions: block-diagram optical/gas/flow paths are self-consistent; exteriors are schematic."),
    "09": ("Covers safety and signage: hazard signs, PPE & emergency, personnel behavior, safety signage. "
           "Compliance: GHS pictograms and ISO 7010 signs follow the published geometry (biohazard and ionizing-radiation trefoils are rotation-symmetry verified); prohibition (red ring + slash) and mandatory (blue disc) forms are standard."),
    "10": ("Covers figure elements: scale reference, figure layout, arrows & connectors, geometry & math, tables & frames, labels & tags, flow connectors. "
           "Use: generic building blocks for publication figures — scale bars, legends, panel skeletons, error bars. "
           "The pure-text math symbols in `geometry-math` (049–058: Σ, ∫, ∂, ∇, ∞, √, ∝, ≤, etc.) rely on math fonts and declare a fallback chain of "
           "`Cambria Math / STIX Two Math / DejaVu Serif`; when embedding in software lacking these fonts, prefer the outline version or embed the font first."),
    "11": ("Covers diagram syntax, flows and charts: flowchart syntax, software diagrams & UML, charts & plots, P&ID & unit operations, physics optics & circuits. "
           "Compliance: flowchart shapes follow ANSI/ISO 5807; P&ID symbols follow published ISA-5.1 symbology; circuit symbols follow common IEC/ANSI practice."),
    "12": ("Covers general icons and UI: two icon sets (line icons and color-accent icons). All sit on a 24×24 or 48×48 grid for UI and small in-figure use."),
}


def build_spec(index, cid, dirname, zhen, en_name, per_cat):
    subs = subdirs_of(dirname)
    n_total = sum(n for *_x, n in subs)
    cs, cf = per_cat[dirname]
    nav_zh, nav_en = [], []
    if index > 0:
        p = CATS[index - 1]
        nav_zh.append(f"上一类：[{p[0]} {p[2]}](../{p[0]}-{p[1]}/SPEC.md)")
        nav_en.append(f"Previous: [{p[0]} {short_en(p[3])}](../{p[0]}-{p[1]}/SPEC.en.md)")
    if index < len(CATS) - 1:
        n = CATS[index + 1]
        nav_zh.append(f"下一类：[{n[0]} {n[2]}](../{n[0]}-{n[1]}/SPEC.md)")
        nav_en.append(f"Next: [{n[0]} {short_en(n[3])}](../{n[0]}-{n[1]}/SPEC.en.md)")

    z = [f"# {cid} · {zhen}\n"]
    z.append(f"**{en_name}** · {n_total} 个素材 · {len(subs)} 个子目录\n")
    z.append(f"> 语言：中文 · [English](SPEC.en.md) · [返回全库 README](../../README.md)\n")
    z.append("## 本类范围\n")
    z.append(SPEC_TEXT[cid] + "\n")
    z.append("## 子目录构成\n")
    z += md_table(["子目录", "中文名称", "English name", "素材数"],
                  [[f"`{sid}`", szh, sen, n] for sid, szh, sen, n in subs])
    z.append(f"| **合计** | | | **{n_total}** |\n")
    z.append("## 画风与形态分布\n")
    z += md_table(["series", "名称", "素材数", "占比"],
                  [[f"`{k}`", SERIES_NAME_ZH[k], cs[k], pct(cs[k], n_total)] for k in SERIES_KEYS])
    z.append("")
    z += md_table(["format", "含义", "素材数", "占比"],
                  [[f"`{k}`", FORMAT_NAME_ZH[k], cf[k], pct(cf[k], n_total)] for k in FORMAT_KEYS])
    z.append("")
    z.append("## 规格与约定\n")
    z.append("- **命名**：中文原图 `NNN-slug.svg`，英文变体 `NNN-slug.en.svg`；三位序号在本子目录内从 001 连续，slug 全库唯一、纯 ASCII 小写 kebab-case。")
    z.append("- **构成**：单文件 SVG，零脚本、零外链、零内嵌位图；颜色一律字面 hex。")
    z.append("- **字体**：中文版 `'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif`，英文版 `Inter,Helvetica,Arial,sans-serif`。")
    z.append("- **许可**：CC BY 4.0，文件内嵌 `data-license=\"CC-BY-4.0\"` 与 `data-copyright=\"ZengZichao\"`；条目元数据见本目录 `manifest.json`。")
    z.append("- **索引**：全库索引见 [`assets/manifest.json`](../../assets/manifest.json)；本类索引见 [`manifest.json`](manifest.json)。")
    z.append("")
    if nav_zh:
        z.append(" · ".join(nav_zh) + "\n")
    z += related_docs("../../", True)
    spec_zh = "\n".join(z)

    e = [f"# {cid} · {en_name}\n"]
    e.append(f"**{zhen}** · {n_total} assets · {len(subs)} subfolders\n")
    e.append("> Language: English · [中文](SPEC.md) · [Back to README](../../README.en.md)\n")
    e.append("## Scope\n")
    e.append(SPEC_TEXT_EN[cid] + "\n")
    e.append("## Subfolders\n")
    e += md_table(["Subfolder", "Chinese name", "Name", "Assets"],
                  [[f"`{sid}`", szh, sen, n] for sid, szh, sen, n in subs])
    e.append(f"| **Total** | | | **{n_total}** |\n")
    e.append("## Series and formats\n")
    e += md_table(["series", "Name", "Assets", "Share"],
                  [[f"`{k}`", SERIES_NAME_EN[k], cs[k], pct(cs[k], n_total)] for k in SERIES_KEYS])
    e.append("")
    e += md_table(["format", "Meaning", "Assets", "Share"],
                  [[f"`{k}`", FORMAT_NAME_EN[k], cf[k], pct(cf[k], n_total)] for k in FORMAT_KEYS])
    e.append("")
    e.append("## Specs and conventions\n")
    e.append("- **Naming**: Chinese originals `NNN-slug.svg`, English variants `NNN-slug.en.svg`; three-digit numbers run from 001 consecutively within the subfolder, and slugs are globally unique lowercase ASCII kebab-case.")
    e.append("- **Markup**: single-file SVG with no scripts, no external references and no embedded bitmaps; colors are literal hex only.")
    e.append("- **Fonts**: Chinese text `'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif`; English variants `Inter,Helvetica,Arial,sans-serif`.")
    e.append("- **License**: CC BY 4.0, embedded as `data-license=\"CC-BY-4.0\"` and `data-copyright=\"ZengZichao\"`; entry metadata lives in this folder's `manifest.json`.")
    e.append("- **Index**: library index in [`assets/manifest.json`](../../assets/manifest.json); category index in [`manifest.json`](manifest.json).")
    e.append("")
    if nav_en:
        e.append(" · ".join(nav_en) + "\n")
    e += related_docs("../../", False)
    spec_en = "\n".join(e)
    return spec_zh, spec_en


# --------------------------------------------------------------------------- CONTRIBUTING

def build_contributing():
    cz = ["# 贡献指南\n"]
    cz.append("**本库接受素材补充、质检修复与工具改进；所有改动都必须通过 `python3 tools/check_repo.py`。** "
              "本文给出环境、结构、命名、SVG 硬性要求、闸门与提交流程。\n")
    cz.append(lang_switch("CONTRIBUTING.en.md", True) + "\n")
    cz.append("## 目录\n")
    cz.append("- [一、环境](#一环境)")
    cz.append("- [二、新增或修改素材](#二新增或修改素材)")
    cz.append("- [三、结构与命名](#三结构与命名)")
    cz.append("- [四、SVG 硬性要求](#四svg-硬性要求)")
    cz.append("- [五、质检闸门](#五质检闸门)")
    cz.append("- [六、提交与 PR](#六提交与-pr)")
    cz.append("- [相关文档](#相关文档)\n")
    cz.append("## 一、环境\n")
    cz.append("- **Python 3**：全部质检闸门只用标准库，无第三方依赖。")
    cz.append("- **可选渲染依赖**：`pip install -r requirements-dev.txt`（cairosvg / Pillow），仅 `tools/optional/` 的预览渲染工具需要；运行 `npm run previews` 重建预览图。")
    cz.append("- **可选 Node**：Node ≥ 18 与 `npm i -D jsdom`，仅画廊交互测试（`tools/reorg/gallery.test.mjs`）需要。\n")
    cz.append("## 二、新增或修改素材\n")
    cz.append("1. 放入 `assets/<大类>/<子目录>/`；中文原图命名 `NNN-slug.svg`，序号取该子目录下一个未占用的三位数。")
    cz.append("2. 含中文渲染文本的素材必须同时提交英文变体 `NNN-slug.en.svg`（可用 `python3 tools/derive_en_variants.py` 派生后人工润色）。")
    cz.append("3. 更新所在子目录的 `manifest.json`：`name_zh`、`name_en`、`tags`（≥3）、`series`、`format`、`canvas` 必填。")
    cz.append("4. 同步类别 `manifest.json` 与顶层 `assets/manifest.json` 的子目录/分类计数。")
    cz.append("5. 运行 `python3 tools/check_repo.py`，必须全绿。")
    cz.append("6. 若分类、计数或画风发生变化，运行 `python3 tools/reorg/docs_gen.py` 重新生成文档与 `CITATION.cff`。\n")
    cz.append("## 三、结构与命名\n")
    cz += md_table(["对象", "规则"], [
        ["大类目录", "`NNN-name/`：两位编号 + 小写 kebab-case，共 12 个"],
        ["子目录", "小写 kebab-case，每类 1–12 个"],
        ["素材文件", "`NNN-slug.svg` / `NNN-slug.en.svg`，slug 全库唯一"],
        ["序号", "三位数（001 起），在同一子目录内连续、不跳号"],
        ["manifest 条目", "name_zh / name_en / tags(≥3) / series / format / canvas / license / license_uri / attribution"],
    ])
    cz.append("")
    cz.append("## 四、SVG 硬性要求\n")
    cz.append("- **零脚本、零外链、零内嵌位图**：不出现 `<script>`，不引用外部 `href`，不嵌 `<image>` 位图。")
    cz.append("- **颜色**：一律字面 hex（或 `none` / `currentColor`），不用命名色、`rgb()` 或外部渐变引用。")
    cz.append("- **字体**：中文版 `'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif`；英文版 `Inter,Helvetica,Arial,sans-serif`。")
    cz.append("- **字号下限**：常规画布 7，微型图标 4；标签零重叠、文字不出画。")
    cz.append("- **许可元数据**：每个文件内嵌 `data-license=\"CC-BY-4.0\" data-copyright=\"ZengZichao\"`。\n")
    cz.append("## 五、质检闸门\n")
    cz += md_table(["命令", "作用"], [
        ["`python3 tools/check_repo.py`", "素材总闸门：结构、命名、序号、manifest 严格字段、SVG 安全、许可、CJK 字体链、字号下限、标签零重叠、文字出画、安全标志对称、zh-en 配对"],
        ["`python3 tools/check_site.py`", "`index.html` 内联数据与 `assets/`、manifest 一一对应，且页面自包含"],
        ["`python3 tools/reorg/docs_gen.py --check`", "校验全部文档与生成器一致（无手工漂移）"],
        ["`python3 tools/derive_en_variants.py --strict`", "校验 zh/en 双语覆盖完整"],
        ["`python3 tools/legibility.py` / `tools/fix_label_overlap.py --check` / `tools/fix_text_overflow.py` / `tools/check_symbol_symmetry.py`", "单项定位字号、重叠、出画与对称问题"],
    ])
    cz.append("")
    cz.append("## 六、提交与 PR\n")
    cz.append("- 一次提交只做一件事；提交信息一行说明范围，例如 `assets(08): add 012-centrifuge`。")
    cz.append("- PR 描述列出：改动范围、`check_repo.py` 结果、是否新增 `.en.svg`、是否重新生成文档。")
    cz.append("- 新增素材请注明科学依据（教材、文献或标准），便于评审核对。")
    cz.append("- **不要手工修改生成产物**：`index.html`、`site/`、`README*`、`assets/*/SPEC*`、`DEPLOY*`、`NOTICE*`、`SECURITY*`、`CHANGELOG*`、`CITATION.cff` 均由生成器产出，改生成器后重跑。\n")
    cz += related_docs("", True)
    contrib_zh = "\n".join(cz)

    ce = ["# Contributing\n"]
    ce.append("**Contributions of assets, QA fixes and tooling improvements are welcome; every change must pass `python3 tools/check_repo.py`.** "
              "This page covers environment, structure, naming, hard SVG rules, gates and the submission flow.\n")
    ce.append(lang_switch("CONTRIBUTING.en.md", False) + "\n")
    ce.append("## Contents\n")
    ce.append("- [1. Environment](#1-environment)")
    ce.append("- [2. Adding or editing assets](#2-adding-or-editing-assets)")
    ce.append("- [3. Structure and naming](#3-structure-and-naming)")
    ce.append("- [4. Hard SVG requirements](#4-hard-svg-requirements)")
    ce.append("- [5. Quality gates](#5-quality-gates)")
    ce.append("- [6. Commits and pull requests](#6-commits-and-pull-requests)")
    ce.append("- [Related documents](#related-documents)\n")
    ce.append("## 1. Environment\n")
    ce.append("- **Python 3**: every gate uses the standard library only, with no third-party dependency.")
    ce.append("- **Optional rendering deps**: `pip install -r requirements-dev.txt` (cairosvg / Pillow), only for the preview tools under `tools/optional/`; run `npm run previews` to rebuild the preview images.")
    ce.append("- **Optional Node**: Node ≥ 18 and `npm i -D jsdom`, only for gallery interaction tests (`tools/reorg/gallery.test.mjs`).\n")
    ce.append("## 2. Adding or editing assets\n")
    ce.append("1. Place files in `assets/<category>/<subfolder>/`; name Chinese originals `NNN-slug.svg`, taking the next free three-digit number in that subfolder.")
    ce.append("2. Assets with rendered Chinese text must ship an English variant `NNN-slug.en.svg` (derive with `python3 tools/derive_en_variants.py`, then polish).")
    ce.append("3. Update the subfolder `manifest.json`: `name_zh`, `name_en`, `tags` (≥3), `series`, `format` and `canvas` are required.")
    ce.append("4. Keep the category `manifest.json` and the root `assets/manifest.json` subfolder/category counts in sync.")
    ce.append("5. `python3 tools/check_repo.py` must pass fully.")
    ce.append("6. If categories, counts or series changed, run `python3 tools/reorg/docs_gen.py` to regenerate the docs and `CITATION.cff`.\n")
    ce.append("## 3. Structure and naming\n")
    ce += md_table(["Item", "Rule"], [
        ["Category folder", "`NNN-name/`: two-digit number + lowercase kebab-case, 12 in total"],
        ["Subfolder", "lowercase kebab-case, 1–12 per category"],
        ["Asset file", "`NNN-slug.svg` / `NNN-slug.en.svg`, slug globally unique"],
        ["Numbering", "three digits from 001, consecutive within a subfolder"],
        ["Manifest entry", "name_zh / name_en / tags(≥3) / series / format / canvas / license / license_uri / attribution"],
    ])
    ce.append("")
    ce.append("## 4. Hard SVG requirements\n")
    ce.append("- **No scripts, no external references, no embedded bitmaps**: no `<script>`, no external `href`, no `<image>` bitmaps.")
    ce.append("- **Colors**: literal hex only (or `none` / `currentColor`); no named colors, `rgb()` or external gradient references.")
    ce.append("- **Fonts**: Chinese text `'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif`; English variants `Inter,Helvetica,Arial,sans-serif`.")
    ce.append("- **Minimum type size**: 7 on regular canvases, 4 on micro icons; zero label overlap and no text outside the viewBox.")
    ce.append("- **License metadata**: every file embeds `data-license=\"CC-BY-4.0\" data-copyright=\"ZengZichao\"`.\n")
    ce.append("## 5. Quality gates\n")
    ce += md_table(["Command", "Purpose"], [
        ["`python3 tools/check_repo.py`", "Asset gate: structure, naming, numbering, strict manifest fields, SVG safety, licensing, CJK font stacks, minimum type size, zero label overlap, text overflow, safety-symbol symmetry, zh/en pairing"],
        ["`python3 tools/check_site.py`", "Inline data in `index.html` matches `assets/` and manifests one-to-one, and the page is self-contained"],
        ["`python3 tools/reorg/docs_gen.py --check`", "Verify every document matches the generator (no manual drift)"],
        ["`python3 tools/derive_en_variants.py --strict`", "Verify complete zh/en coverage"],
        ["`python3 tools/legibility.py` / `tools/fix_label_overlap.py --check` / `tools/fix_text_overflow.py` / `tools/check_symbol_symmetry.py`", "Locate type-size, overlap, overflow and symmetry issues individually"],
    ])
    ce.append("")
    ce.append("## 6. Commits and pull requests\n")
    ce.append("- One concern per commit; a one-line message states the scope, e.g. `assets(08): add 012-centrifuge`.")
    ce.append("- In the PR description list the scope, the `check_repo.py` result, whether a new `.en.svg` was added and whether docs were regenerated.")
    ce.append("- For new assets, cite the scientific basis (textbook, paper or standard) so reviewers can verify.")
    ce.append("- **Never edit generated artifacts by hand**: `index.html`, `site/`, `README*`, `assets/*/SPEC*`, `DEPLOY*`, `NOTICE*`, `SECURITY*`, `CHANGELOG*` and `CITATION.cff` are generated — change the generator and re-run it.\n")
    ce += related_docs("", False)
    contrib_en = "\n".join(ce)
    return contrib_zh, contrib_en


# --------------------------------------------------------------------------- DEPLOY

def build_deploy(mb, repo_mb, avg_kb, n_svg, total, en_n):
    dz = ["# 部署到 GitHub Pages\n"]
    dz.append("**SciGlyph 的画廊是零构建静态站点：`index.html` 内联全部素材索引，缩略图按相对路径引用 `assets/…`，没有打包步骤，也没有后端。** "
              "Pages 只需把仓库文件原样发布出去。\n")
    dz.append(lang_switch("DEPLOY.en.md", True) + "\n")
    dz.append("## 目录\n")
    dz.append("- [一、发布前自检](#一发布前自检)")
    dz.append("- [二、开启 Pages（分支部署）](#二开启-pages分支部署)")
    dz.append("- [三、可选：用 Actions 先跑闸门](#三可选用-actions-先跑闸门)")
    dz.append("- [四、改了什么之后](#四改了什么之后)")
    dz.append("- [五、访问控制与容量](#五访问控制与容量)")
    dz.append("- [相关文档](#相关文档)\n")
    dz.append("## 一、发布前自检\n")
    dz.append("```bash")
    dz.append("python3 tools/check_repo.py        # 素材与元数据总闸门")
    dz.append("python3 tools/check_site.py        # 画廊索引新鲜度、一一对应与发布文档链接")
    dz.append("python3 tools/reorg/docs_gen.py --check  # 文档与生成器同步")
    dz.append("python3 tools/derive_en_variants.py --strict  # 中英文变体覆盖")
    dz.append("python3 tools/build_site.py        # 装配发布产物到 site/")
    dz.append("python3 -m http.server -d site 8000  # 本地预览")
    dz.append("```\n")
    dz.append(f"浏览器打开 <http://localhost:8000/> 核对与线上一致的效果。`site/` 是可重建产物，已在 `.gitignore` 中，不要提交。\n")
    dz.append("> 直接双击 `index.html` 也能浏览与搜索；但 `check_site.py` 要求页面无 `fetch()`、无外部脚本与外链资源，"
              "若该项失败，说明 `index.html` 被手工改过，应回到 `tools/reorg/build_gallery.py` 重新生成后再发布。\n")
    dz.append("## 二、开启 Pages（分支部署）\n")
    dz.append(f"线上站点：<{SITE_URL}>\n")
    dz.append("当前采用**分支部署**（零构建，够用且最省事）：\n")
    dz.append("1. 仓库 **Settings → Pages → Build and deployment**，Source 选 **Deploy from a branch**，分支 `main` / 目录 `/`。")
    dz.append(f"2. 保存后 GitHub 构建 `main` 根目录的**整仓文件**（按 4 KB 块估算约 {repo_mb:.1f} MB，含 `tools/`、文档与各分类 SPEC），站点入口为 `index.html`。")
    dz.append(f"3. 访客实际加载的画廊与素材约 {mb:.1f} MB；`build_site.py` 可装配这份精简产物到 `site/`，但分支部署并不读取 `site/`。")
    dz.append("4. 之后每次推送到 `main` 都会自动重新发布。\n")
    dz.append("## 三、质量闸门与可选 Actions 部署\n")
    dz.append("仓库内置 `.github/workflows/qa.yml`，在 push / pull request 时运行 `check_repo.py`、`check_site.py`、"
              "`docs_gen.py --check`、`derive_en_variants.py --strict` 与画廊测试；**它只做质检，不负责部署**。\n")
    dz.append("Pages 仍保持分支部署。若要改为 GitHub Actions 部署，需要另行新增 `pages.yml` 并把 Pages 的 Source 改为 **GitHub Actions**；"
              "这会切换发布来源，必须先在仓库副本或预览地址验证线上站点不会中断，再在主仓启用。\n")
    dz.append("## 四、改了什么之后\n")
    dz += md_table(["改了什么", "需要重跑"], [
        ["`assets/**` 里的 SVG", "`python3 tools/check_repo.py`"],
        ["manifest 的名称 / 描述 / 标签 / 画风", "`python3 tools/reorg/build_gallery.py` 重新生成 `index.html`"],
        ["新增或删除素材", "`build_gallery.py` + `check_site.py`"],
        ["分类、计数或画风变化", "`python3 tools/reorg/docs_gen.py`（文档与 `CITATION.cff`）"],
        ["准备发布", "`python3 tools/build_site.py`，或直接推送 `main`（分支部署）"],
    ])
    dz.append("")
    dz.append("`index.html` 由 `tools/reorg/build_gallery.py` 生成，请勿手工编辑，否则下一次生成会覆盖你的改动。\n")
    dz.append("## 五、访问控制与容量\n")
    dz.append("- GitHub Pages 的项目站点是公开可访问的；免费版不支持给 Pages 加密码。")
    dz.append(f"- 单站点软上限 1 GB、每月 100 GB 带宽；分支部署发布整仓（按 4 KB 块估算约 {repo_mb:.1f} MB），"
              f"其中画廊与素材（`build_site.py` 精简产物）约 {mb:.1f} MB"
              f"（{total} 个主素材 + {en_n} 个英文变体，共 {n_svg} 个 SVG，平均约 {avg_kb:.1f} KB），远低于限制。")
    dz.append("- 根目录 `.nojekyll` 让 Pages 跳过 Jekyll，避免下划线开头的路径被忽略；`build_site.py` 也会在 `site/` 写一份。\n")
    dz += related_docs("", True)
    deploy_zh = "\n".join(dz)

    de = ["# Deploying to GitHub Pages\n"]
    de.append("**The SciGlyph gallery is a build-free static site: `index.html` inlines the whole asset index and thumbnails reference `assets/…` by relative path. "
              "There is no bundler and no backend**, so Pages only has to serve the repository files as they are.\n")
    de.append(lang_switch("DEPLOY.en.md", False) + "\n")
    de.append("## Contents\n")
    de.append("- [1. Verify before publishing](#1-verify-before-publishing)")
    de.append("- [2. Turn Pages on (branch deployment)](#2-turn-pages-on-branch-deployment)")
    de.append("- [3. Optional: run the gates via Actions](#3-optional-run-the-gates-via-actions)")
    de.append("- [4. After changing anything](#4-after-changing-anything)")
    de.append("- [5. Access and capacity](#5-access-and-capacity)")
    de.append("- [Related documents](#related-documents)\n")
    de.append("## 1. Verify before publishing\n")
    de.append("```bash")
    de.append("python3 tools/check_repo.py        # asset and metadata gate")
    de.append("python3 tools/check_site.py        # gallery freshness, one-to-one mapping and published doc links")
    de.append("python3 tools/reorg/docs_gen.py --check  # docs match the generator")
    de.append("python3 tools/derive_en_variants.py --strict  # zh/en variant coverage")
    de.append("python3 tools/build_site.py        # assemble the publishable artifact into site/")
    de.append("python3 -m http.server -d site 8000  # local preview")
    de.append("```\n")
    de.append("Open <http://localhost:8000/> for the exact experience served online. `site/` is a rebuildable artifact, already git-ignored — never commit it.\n")
    de.append("> Double-clicking `index.html` also browses and searches; but `check_site.py` requires no `fetch()`, no external scripts and no external resources. "
              "If that check fails, `index.html` was edited by hand — regenerate it with `tools/reorg/build_gallery.py` before publishing.\n")
    de.append("## 2. Turn Pages on (branch deployment)\n")
    de.append(f"Live site: <{SITE_URL}>\n")
    de.append("The site currently uses **branch deployment** (build-free and sufficient):\n")
    de.append("1. In **Settings → Pages → Build and deployment**, set Source to *Deploy from a branch*, branch `main`, folder `/`.")
    de.append(f"2. GitHub then builds the **whole repository tree** at the `main` root (about {repo_mb:.1f} MB at a 4 KB block estimate, including `tools/`, docs and per-category SPECs); the site entry is `index.html`.")
    de.append(f"3. Visitors actually load about {mb:.1f} MB of gallery and assets; `build_site.py` can assemble that lean artifact into `site/`, but branch deployment does not read `site/`.")
    de.append("4. Every later push to `main` republishes automatically.\n")
    de.append("## 3. Quality gates and optional Actions deployment\n")
    de.append("The repository ships `.github/workflows/qa.yml`, which runs `check_repo.py`, `check_site.py`, "
              "`docs_gen.py --check`, `derive_en_variants.py --strict` and the gallery tests on pushes and pull requests; "
              "**it only runs QA, it does not deploy**.\n")
    de.append("Pages stays on branch deployment. Switching to GitHub Actions deployment requires a separate `pages.yml` and "
              "changing the Pages Source to **GitHub Actions**; that changes the publishing source, so verify on a fork or preview URL "
              "that the live site will not be interrupted before enabling it on the main repository.\n")
    de.append("## 4. After changing anything\n")
    de += md_table(["What changed", "Re-run"], [
        ["SVGs under `assets/**`", "`python3 tools/check_repo.py`"],
        ["names / descriptions / tags / series in manifests", "`python3 tools/reorg/build_gallery.py` to regenerate `index.html`"],
        ["assets added or removed", "`build_gallery.py` + `check_site.py`"],
        ["categories, counts or series changed", "`python3 tools/reorg/docs_gen.py` (documentation and `CITATION.cff`)"],
        ["ready to publish", "`python3 tools/build_site.py`, or push `main` (branch deployment)"],
    ])
    de.append("")
    de.append("`index.html` is generated by `tools/reorg/build_gallery.py`; edit the generator or the manifests instead, otherwise the next run overwrites your edits.\n")
    de.append("## 5. Access and capacity\n")
    de.append("- Project Pages sites are public to anyone with the URL; the free plan cannot password-protect them.")
    de.append(f"- Soft limits are 1 GB per site and 100 GB of monthly bandwidth. Branch deployment publishes the whole repository, "
              f"about {repo_mb:.1f} MB at a 4 KB block estimate; the gallery and assets actually served (the lean `build_site.py` artifact) are about {mb:.1f} MB "
              f"({total} base assets plus {en_n} English variants, {n_svg} SVGs, averaging about {avg_kb:.1f} KB) — far below both.")
    de.append("- The root `.nojekyll` makes Pages skip Jekyll so underscore-prefixed paths are never dropped; `build_site.py` writes one into `site/` too.\n")
    de += related_docs("", False)
    deploy_en = "\n".join(de)
    return deploy_zh, deploy_en


# --------------------------------------------------------------------------- NOTICE

def build_notice():
    nz = """SciGlyph · 科研绘图素材库 NOTICE

版权所有 (c) 2026 ZengZichao · https://github.com/ZengZichao

1. 许可范围
   - assets/ 下的全部 SVG 素材（含 .en.svg）采用 CC BY 4.0：
     https://creativecommons.org/licenses/by/4.0/
   - tools/、index.html 等代码采用 MIT（见 LICENSE）。
   - 文档（README、SPEC、CONTRIBUTING、DEPLOY、NOTICE、SECURITY、CHANGELOG、CITATION.cff）采用 CC BY 4.0。
   - 每个素材文件内嵌 data-license="CC-BY-4.0" 与 data-copyright="ZengZichao"，
     manifest 每条含 license / license_uri / attribution。

2. 署名方式
   使用素材请署名：ZengZichao · CC BY 4.0（附许可链接即可）。
   图注建议：Figures: SciGlyph (ZengZichao, CC BY 4.0), https://github.com/ZengZichao/SciGlyph
   机器可读引用元数据见 CITATION.cff。

3. AI 生成声明
   本库素材由 AI（大模型）辅助生成，经人工审查与程序化质检后发布，仍可能存在
   科学性或事实性误差。使用者应自行核实图中信息（形态、数值、术语、安全标志语义等），
   正式发表前请对照权威文献与官方标准。

4. 安全标志声明
   09-safety-signage 依据 ISO 361 / ISO 7010 / GHS 的公开几何定义绘制，仅为教学与
   研究示意用途；正式合规标识请以各国标准发布物为准。

5. 第三方内容
   仓库未引入第三方素材库、图标集或字体文件；SVG 仅引用系统字体族名，不内嵌字体。
   流程图与 P&ID 形状依据 ANSI/ISO 5807、ISA-5.1 等公开符号惯例绘制，标准文本不随库分发。

6. 相关文档
   README.md / README.en.md · README-SERIES.md · CONTRIBUTING.md · DEPLOY.md ·
   SECURITY.md / SECURITY.en.md · CHANGELOG.md / CHANGELOG.en.md ·
   CITATION.cff · LICENSE.md / LICENSE / LICENSE-ASSETS
   https://github.com/ZengZichao/SciGlyph
"""
    ne = """SciGlyph · Library NOTICE

Copyright (c) 2026 ZengZichao · https://github.com/ZengZichao

1. License scope
   - All SVG assets under assets/ (including .en.svg) are licensed CC BY 4.0:
     https://creativecommons.org/licenses/by/4.0/
   - Code in tools/ and index.html is MIT-licensed (see LICENSE).
   - Documentation (README, SPEC, CONTRIBUTING, DEPLOY, NOTICE, SECURITY, CHANGELOG, CITATION.cff) is CC BY 4.0.
   - Every asset file embeds data-license="CC-BY-4.0" and data-copyright="ZengZichao";
     every manifest entry carries license / license_uri / attribution.

2. Attribution
   Please credit: ZengZichao · CC BY 4.0 (a link to the license suffices).
   Suggested figure caption: Figures: SciGlyph (ZengZichao, CC BY 4.0), https://github.com/ZengZichao/SciGlyph
   Machine-readable citation metadata is in CITATION.cff.

3. AI-generated notice
   The assets were produced with the assistance of AI models, then human-reviewed and
   checked by automated QA; errors may still remain. Users are responsible for verifying
   the accuracy of any figure (morphology, values, terminology, safety-sign semantics)
   against authoritative sources before formal publication.

4. Safety signage statement
   Signs in 09-safety-signage are drawn after the published geometry of ISO 361 /
   ISO 7010 / GHS, for teaching and research illustration only; use officially issued
   artwork for regulatory signage.

5. Third-party content
   The repository bundles no third-party asset library, icon set or font file; SVGs only
   reference system font family names and embed no fonts. Flowchart and P&ID shapes follow
   public symbol conventions (ANSI/ISO 5807, ISA-5.1); the standards themselves are not distributed.

6. Related documents
   README.md / README.en.md · README-SERIES.md · CONTRIBUTING.md · DEPLOY.md ·
   SECURITY.md / SECURITY.en.md · CHANGELOG.md / CHANGELOG.en.md ·
   CITATION.cff · LICENSE.md / LICENSE / LICENSE-ASSETS
   https://github.com/ZengZichao/SciGlyph
"""
    return nz, ne


# --------------------------------------------------------------------------- CITATION

def build_citation(total, en_n):
    lines = [
        "# Citation File Format (CFF) 1.2.0 — https://citation-file-format.github.io/",
        "# 本文件由 tools/reorg/docs_gen.py 生成，请勿手工修改。",
        "cff-version: 1.2.0",
        'message: "如果这些素材对您的工作有帮助，请按以下方式引用（CC BY 4.0 同时要求署名）。'
        '素材由 AI 辅助生成，使用前请自行核实科学准确性。 / If this library helps your work, please cite it as below '
        '(CC BY 4.0 also requires attribution). Assets are AI-assisted; verify scientific accuracy before use."',
        f'title: "SciGlyph: AI-assisted Scientific Illustration Asset Library ({len(CATS)} categories, {total} SVG assets)"',
        "abstract: >-",
        f"  SciGlyph is a static, dependency-free SVG asset library for scientific figures: {total} base",
        f"  assets plus {en_n} English-text variants, organized into {len(CATS)} discipline categories and",
        "  five visual series (classic / atlas / icon24 / primitives / labflow). Assets are licensed",
        "  CC BY 4.0; the gallery page and tooling are MIT.",
        "type: dataset",
        "authors:",
        '  - family-names: "Zeng"',
        '    given-names: "Zichao"',
        '    alias: "ZengZichao"',
        '    website: "https://github.com/ZengZichao"',
        f'repository-code: "{REPO_URL}"',
        f'url: "{SITE_URL}"',
        "license:",
        "  - CC-BY-4.0",
        "  - MIT",
        "keywords:",
        "  - scientific-illustration",
        "  - svg",
        "  - microbiology",
        "  - genetics",
        "  - phylogenetics",
        "  - laboratory-equipment",
        "  - safety-signage",
        "  - flowchart",
        "  - chart-primitives",
        f"date-released: {RELEASE_DATE}",
        "preferred-citation:",
        "  type: dataset",
        '  title: "SciGlyph: AI-assisted Scientific Illustration Asset Library"',
        "  authors:",
        '    - family-names: "Zeng"',
        '      given-names: "Zichao"',
        '      alias: "ZengZichao"',
        f"  year: {RELEASE_DATE[:4]}",
        f'  repository-code: "{REPO_URL}"',
        "  license: CC-BY-4.0",
    ]
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- SECURITY / CHANGELOG

def build_security():
    sz = ["# 安全策略\n"]
    sz.append(lang_switch("SECURITY.en.md", True) + "\n")
    sz.append("## 报告漏洞\n")
    sz.append("请使用 GitHub Security Advisories 的私密报告功能，不要通过公开 Issue、Pull Request 或 Discussions 披露未修复的问题：\n")
    sz.append("1. 打开 <https://github.com/ZengZichao/SciGlyph/security/advisories>；")
    sz.append("2. 选择 **Report a vulnerability**；")
    sz.append("3. 在私密 advisory 中填写受影响路径、复现步骤、影响范围与建议修复（如有）。\n")
    sz.append("本仓库不通过电子邮件收集漏洞报告。\n")
    sz.append("## 适用范围\n")
    sz.append("- **素材与画廊**：SVG 脚本注入、外部引用、内嵌位图、内容欺骗或误导性科学表达。")
    sz.append("- **工具链**：`tools/**` 中的路径穿越、任意文件写入、命令执行与发布链路问题。")
    sz.append("- **第三方依赖**：请注明依赖包名与受影响范围，并优先向对应上游项目报告。\n")
    sz.append("## 处理流程\n")
    sz.append("维护者会在私密 advisory 中确认与评估，协调修复和公开时间；修复合并后再公开细节。\n")
    sz += related_docs("", True)
    sec_zh = "\n".join(sz)

    se = ["# Security Policy\n"]
    se.append(lang_switch("SECURITY.en.md", False) + "\n")
    se.append("## Reporting a vulnerability\n")
    se.append("Please use GitHub Security Advisories for private reporting. Do not disclose unfixed issues through public issues, pull requests or discussions:\n")
    se.append("1. Open <https://github.com/ZengZichao/SciGlyph/security/advisories>;")
    se.append("2. Choose **Report a vulnerability**;")
    se.append("3. Describe the affected paths, reproduction steps, impact and suggested fix (if any) in the private advisory.\n")
    se.append("This repository does not collect vulnerability reports by email.\n")
    se.append("## Scope\n")
    se.append("- **Assets and gallery**: SVG script injection, external references, embedded bitmaps, deceptive content or misleading scientific representation.")
    se.append("- **Tooling**: path traversal, arbitrary file writes, command execution and publishing-pipeline issues under `tools/**`.")
    se.append("- **Third-party dependencies**: state the package name and affected range, and report upstream first where applicable.\n")
    se.append("## Process\n")
    se.append("Maintainers will triage and assess the report in the private advisory, coordinate a fix and disclosure timeline, and publish details after the fix is merged.\n")
    se += related_docs("", False)
    sec_en = "\n".join(se)
    return sec_zh, sec_en


def build_changelog():
    cz = ["# 变更记录\n"]
    cz.append(lang_switch("CHANGELOG.en.md", True) + "\n")
    cz.append("本文件按日期记录主要变更，不按发布批次分组。\n")
    cz.append("## 2026-12-16\n")
    cz.append("- 完成全库复查修复：统一 2830 个素材的展示名、描述与根元数据，补全短描述并清理关键词残留；新增展示名唯一性、描述语言、SVG 与 manifest 一致性闸门。")
    cz.append("- 许可文件整理为标准 MIT 正文，许可范围说明移入 `LICENSE.md`；GitHub 许可识别恢复为 MIT。")
    cz.append("- 新增 QA 工作流，串联素材、站点、文档与中英文变体闸门及画廊测试；CI 依赖调整为兼容 Node 20 的 jsdom。")
    cz.append("- 站点发布补齐各分类 SPEC 与部署文档，并校验发布产物的文档链接；部署说明区分整仓发布与精简产物体积。\n")
    cz.append("## 2026-12-14\n")
    cz.append("- 画廊重做：统一由生成器产出，新增搜索、筛选、收藏、批量下载、命令面板与亮暗主题。")
    cz.append("- 素材全量修复：修复全库科学表达与绘制问题，强化命名、许可、字号、重叠、出画与可渲染性闸门。")
    cz.append("- 文档体系重构：README、README-SERIES、12 类 SPEC、CONTRIBUTING、DEPLOY、NOTICE 与 CITATION 统一由生成器产出，中英文结构对等。")
    cz.append("- 清理项目级发布标识与 Git 标签。\n")
    cz += related_docs("", True)
    ch_zh = "\n".join(cz)

    ce = ["# Change log\n"]
    ce.append(lang_switch("CHANGELOG.en.md", False) + "\n")
    ce.append("This file records notable changes by date, not by release batch.\n")
    ce.append("## 2026-12-16\n")
    ce.append("- Completed the repository-wide review fixes: unified display names, descriptions and root metadata for 2830 assets, expanded short descriptions and removed keyword residue; added gates for globally unique display names, description language and SVG/manifest consistency.")
    ce.append("- Reworked the license files into the standard MIT text, moved scope notes into `LICENSE.md`, and restored MIT detection on GitHub.")
    ce.append("- Added a QA workflow covering assets, site, docs, bilingual variants and gallery tests; adjusted the CI dependency to a Node 20 compatible jsdom.")
    ce.append("- Published per-category SPEC files and deployment docs on the site, validated published doc links, and clarified whole-repository versus lean-artifact sizes in the deployment guide.\n")
    ce.append("## 2026-12-14\n")
    ce.append("- Rebuilt the gallery through the generator: search, filters, favorites, batch download, command palette and light/dark themes.")
    ce.append("- Full asset repair: fixed scientific and visual issues library-wide and strengthened naming, licensing, type-size, overlap, overflow and renderability gates.")
    ce.append("- Documentation system refactor: README, README-SERIES, 12 category SPECs, CONTRIBUTING, DEPLOY, NOTICE and CITATION are generated from one source with matching Chinese/English structure.")
    ce.append("- Removed repository-level release identifiers and Git tags.\n")
    ce += related_docs("", False)
    ch_en = "\n".join(ce)
    return ch_zh, ch_en


# --------------------------------------------------------------------------- 渲染与写盘

def render_all():
    rows, total = cat_rows()
    en_n = en_total()
    ser, fmt, per_cat = dimension_counts()
    mb, avg_kb, n_svg = publish_stats()
    repo_mb = repo_size_mb()

    docs = {}
    r_zh, r_en = build_readme(rows, total, fmt, en_n)
    docs["README.md"] = r_zh
    docs["README.en.md"] = r_en

    s_zh, s_en = build_series(rows, ser, fmt, total, per_cat)
    docs["README-SERIES.md"] = s_zh
    docs["README-SERIES.en.md"] = s_en

    for i, (cid, short, zhen, en_name) in enumerate(CATS):
        dirname = f"{cid}-{short}"
        sp_zh, sp_en = build_spec(i, cid, dirname, zhen, en_name, per_cat)
        docs[f"assets/{dirname}/SPEC.md"] = sp_zh
        docs[f"assets/{dirname}/SPEC.en.md"] = sp_en

    c_zh, c_en = build_contributing()
    docs["CONTRIBUTING.md"] = c_zh
    docs["CONTRIBUTING.en.md"] = c_en

    d_zh, d_en = build_deploy(mb, repo_mb, avg_kb, n_svg, total, en_n)
    docs["DEPLOY.md"] = d_zh
    docs["DEPLOY.en.md"] = d_en

    n_zh, n_en = build_notice()
    docs["NOTICE"] = n_zh
    docs["NOTICE.en.md"] = n_en

    sec_zh, sec_en = build_security()
    docs["SECURITY.md"] = sec_zh
    docs["SECURITY.en.md"] = sec_en

    ch_zh, ch_en = build_changelog()
    docs["CHANGELOG.md"] = ch_zh
    docs["CHANGELOG.en.md"] = ch_en

    docs["CITATION.cff"] = build_citation(total, en_n)
    return docs


def main():
    ap = argparse.ArgumentParser(description="生成 SciGlyph 中英文文档体系")
    ap.add_argument("--check", action="store_true", help="只校验产物是否与生成器一致，不写盘")
    args = ap.parse_args()

    docs = render_all()
    if args.check:
        drift = []
        for rel, text in docs.items():
            path = ROOT / rel
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                drift.append(rel)
        for rel in drift:
            print(f"[drift] {rel}")
        if drift:
            print(f"文档校验：{len(docs)} 份中 {len(drift)} 份与生成器不一致，请运行 python3 tools/reorg/docs_gen.py")
            return 1
        print(f"文档校验：{len(docs)} 份均与生成器一致")
        return 0

    for rel, text in docs.items():
        (ROOT / rel).write_text(text, encoding="utf-8")
    print(f"文档生成：{len(docs)} 份（README×2 / README-SERIES×2 / SPEC×24 / "
          "CONTRIBUTING×2 / DEPLOY×2 / NOTICE×2 / SECURITY×2 / CHANGELOG×2 / CITATION）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
