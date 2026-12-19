# SciGlyph · 科研绘图 SVG 素材库

**一套可直接用于论文配图的科研 SVG 素材库。** 收录 **2830 个主素材**，按 12 个学科大类组织，覆盖插画、示意图表与图标三种形态；另有 260 个 `.en.svg` 英文文本变体。全部为纯静态 SVG，零依赖即可离线浏览。

> ⚠️ **AI 生成声明**：本库全部素材由 AI（大模型）辅助生成，并经人工审查与程序化质检；虽经逐文件校核，仍可能存在科学性或事实性误差。**正式使用（尤其是论文发表）前，请对照权威文献与官方标准自行核实图中信息的准确性。**

## 目录

- [快速开始](#快速开始)
- [预览](#预览)
- [12 个学科大类](#12-个学科大类)
- [素材约定](#素材约定)
- [质检与构建](#质检与构建)
- [目录结构](#目录结构)
- [文档与许可](#文档与许可)

## 快速开始

1. **浏览画廊**：双击根目录 `index.html`，即可离线搜索，按学科、画风系列与形态过滤，并切换中英文与亮暗主题。
2. **取用素材**：在 `assets/` 下找到目标 SVG，直接拖入 Illustrator、Inkscape、Figma 或 Office；图标类使用 `currentColor`，可随文字颜色换肤。
3. **提交校验**：新增或修改素材后运行 `python3 tools/check_repo.py`，结构、命名、许可与渲染问题会被一次性拦下。

## 预览

![全库总览](preview/sciglyph-overview.png)

*全库总览：12 个学科大类的素材分布。*

![五个画风系列](preview/sciglyph-series.png)

*五个画风系列：classic / atlas / icon24 / primitives / labflow。*

![器皿·仪器·安全](preview/sciglyph-lab.png)

*器皿、仪器与安全标识。*

![图版构件·图表·图标](preview/sciglyph-figures.png)

*图版构件、图表与图标。*

## 12 个学科大类

| 编号 | 大类 | 素材数 |
|---|---|---|
| 01-cells-microbes | 细胞与微生物形态结构（Cells & Microbes: Morphology and Structure） | 295 |
| 02-genetics-omics | 遗传信息与组学（Genetics & Omics） | 233 |
| 03-metabolism-phenotype | 代谢与生理表型（Metabolism & Physiological Phenotype） | 105 |
| 04-phylogeny-evolution | 系统发育与进化（Phylogeny & Evolution） | 201 |
| 05-ecology-biotech | 生态·生境与应用（Ecology, Habitats & Applications） | 121 |
| 06-lab-methods | 实验方法与流程（Lab Methods & Workflows） | 140 |
| 07-glassware-consumables | 器皿·耗材与通用器材（Glassware, Consumables & General Labware） | 244 |
| 08-instruments-apparatus | 仪器与装置（Instruments & Apparatus） | 440 |
| 09-safety-signage | 安全·防护与标识（Safety & Signage） | 191 |
| 10-figure-elements | 图版构件（Figure Elements） | 325 |
| 11-diagrams-charts | 图示语法·流程与图表（Diagrams, Flows & Charts） | 437 |
| 12-icons-ui | 通用图标与 UI（Icons & UI） | 98 |
| | **合计** | **2830** |

形态分布：插画 1102 · 示意图表 1224 · 图标 504。

## 素材约定

- **命名**：中文原图 `NNN-slug.svg`，英文变体为同名加 `.en.svg`；三位序号连续，slug 全库唯一、纯 ASCII 小写 kebab-case。
- **双语**：含中文渲染文本的素材均提供 `.en.svg` 英文版。
- **构成**：零脚本、零外链、零内嵌位图；颜色一律字面 hex；中文版字体链含 CJK 回退族。
- **许可元数据**：每个文件内嵌 `data-license="CC-BY-4.0" data-copyright="ZengZichao"`；manifest 每条含 license / license_uri / attribution。
- **索引**：`assets/manifest.json` 为全库索引，列出分类、子目录、计数、series/format 与许可信息。

## 质检与构建

| 命令 | 作用 |
|---|---|
| `python3 tools/check_repo.py` | 素材总闸门：结构、命名、manifest、SVG 安全、许可、字体链、字号下限、标签零重叠、文字出画、可渲染性、安全标志对称、zh-en 配对 |
| `python3 tools/check_site.py` | 画廊一致性：`index.html` 内联数据与 `assets/`、manifest 一一对应，且页面自包含 |
| `python3 tools/reorg/docs_gen.py` | 统一生成全部文档（README / README-SERIES / 12×SPEC / CONTRIBUTING / DEPLOY / NOTICE / SECURITY / CHANGELOG / CITATION）；产物请勿手工修改 |

> 渲染预览图还需安装 `requirements-dev.txt` 中的依赖（cairosvg、Pillow），然后运行 `npm run previews`（`tools/optional/` 下的可选工具）；画廊交互测试需 Node ≥ 18 与 jsdom。

## 目录结构

```
SciGlyph/
├── index.html               # 单文件画廊（搜索/过滤/中英切换/亮暗主题）
├── assets/                  # 12 个学科大类
│   ├── manifest.json        # 全库索引（分类、计数、series/format、许可）
│   └── 01..12-*/            # 每类：manifest.json + SPEC.md/.en.md + 子目录素材
├── preview/                 # 整合预览图（sciglyph-*.png）
├── tools/                   # 质检、构建与文档生成
│   ├── check_repo.py        # 素材总闸门
│   ├── check_site.py        # 画廊与素材一致性
│   ├── optional/            # 可选渲染工具（缩略图与预览图重建）
│   └── reorg/               # 画廊与文档生成工具
├── README.md / README.en.md / README-SERIES.md / README-SERIES.en.md
├── CONTRIBUTING.md / CONTRIBUTING.en.md / DEPLOY.md / DEPLOY.en.md
├── SECURITY.md / SECURITY.en.md / CHANGELOG.md / CHANGELOG.en.md
├── CITATION.cff / NOTICE / NOTICE.en.md
└── LICENSE (MIT) / LICENSE-ASSETS (CC BY 4.0) / LICENSE.md (许可总纲)
```

## 文档与许可

| 文档 | 内容 |
|---|---|
| [README.md](README.md) / [README.en.md](README.en.md) | 总览、快速开始与全库统计（本页） |
| [README-SERIES.md](README-SERIES.md) / [README-SERIES.en.md](README-SERIES.en.md) | 五个画风系列、三种形态的定义与分布 |
| [assets/01-cells-microbes/SPEC.md](assets/01-cells-microbes/SPEC.md) 等 12 份 / `SPEC.en.md` | 各学科大类的子目录构成、画风与形态分布、科学口径 |
| [CONTRIBUTING.md](CONTRIBUTING.md) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md) | 环境、命名规范、SVG 硬性要求与质检闸门 |
| [DEPLOY.md](DEPLOY.md) / [DEPLOY.en.md](DEPLOY.en.md) | GitHub Pages 部署、发布前自检与容量限制 |
| [SECURITY.md](SECURITY.md) / [SECURITY.en.md](SECURITY.en.md) | 漏洞私密报告渠道与处理流程 |
| [CHANGELOG.md](CHANGELOG.md) / [CHANGELOG.en.md](CHANGELOG.en.md) | 按日期记录的主要变更 |
| [CITATION.cff](CITATION.cff) | 机器可读引用元数据（GitHub 侧栏可直接引用） |
| [NOTICE](NOTICE) / [NOTICE.en.md](NOTICE.en.md) | 许可归属、署名方式、AI 生成与安全标志声明 |
| [LICENSE.md](LICENSE.md) · [LICENSE](LICENSE) · [LICENSE-ASSETS](LICENSE-ASSETS) | 许可总纲、MIT 全文、CC BY 4.0 全文 |

以上文档均由 `python3 tools/reorg/docs_gen.py` 生成，中英文同源；请勿手工修改产物。
