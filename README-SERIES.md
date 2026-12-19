# 五个画风系列

**每个素材在 manifest 中都带 `series`（画风）与 `format`（形态）两个字段，画廊可分别过滤。** 本页给出五个系列的定位、全库分布与选用建议。

> 语言：中文 · [English](README-SERIES.en.md)

## 目录

- [画风系列一览](#画风系列一览)
- [系列与大类的交叉分布](#系列与大类的交叉分布)
- [三种形态](#三种形态)
- [如何选择](#如何选择)
- [字段与闸门](#字段与闸门)
- [相关文档](#相关文档)

## 画风系列一览

| series | 名称 | 定位 | 素材数 | 占比 |
|---|---|---|---|---|
| `classic` | 经典科研插画 | 简洁线稿+低饱和平涂，面向教材与综述正文。 | 174 | 6.1% |
| `atlas` | 微生物图谱 | 图谱级细节：标注引线、比例尺、色盲安全语义色。 | 947 | 33.5% |
| `icon24` | 24×24 线性图标 | 统一网格与线宽，适合界面与图例小尺寸复用。 | 504 | 17.8% |
| `primitives` | 科研通用图元 | 跨学科通用构件：箭头、图表骨架、电路与流程符号。 | 576 | 20.4% |
| `labflow` | 实验室流程与设备 | 设备框图、流程节点与安全标识，强调流程走向可读性。 | 629 | 22.2% |

## 系列与大类的交叉分布

| 大类 | classic | atlas | icon24 | primitives | labflow | 合计 |
|---|---|---|---|---|---|---|
| [01 细胞与微生物形态结构](assets/01-cells-microbes/SPEC.md) | 66 | 196 | 0 | 33 | 0 | 295 |
| [02 遗传信息与组学](assets/02-genetics-omics/SPEC.md) | 4 | 202 | 0 | 27 | 0 | 233 |
| [03 代谢与生理表型](assets/03-metabolism-phenotype/SPEC.md) | 38 | 65 | 0 | 2 | 0 | 105 |
| [04 系统发育与进化](assets/04-phylogeny-evolution/SPEC.md) | 32 | 169 | 0 | 0 | 0 | 201 |
| [05 生态·生境与应用](assets/05-ecology-biotech/SPEC.md) | 24 | 87 | 0 | 10 | 0 | 121 |
| [06 实验方法与流程](assets/06-lab-methods/SPEC.md) | 10 | 130 | 0 | 0 | 0 | 140 |
| [07 器皿·耗材与通用器材](assets/07-glassware-consumables/SPEC.md) | 0 | 0 | 89 | 47 | 108 | 244 |
| [08 仪器与装置](assets/08-instruments-apparatus/SPEC.md) | 0 | 0 | 200 | 17 | 223 | 440 |
| [09 安全·防护与标识](assets/09-safety-signage/SPEC.md) | 0 | 0 | 57 | 0 | 134 | 191 |
| [10 图版构件](assets/10-figure-elements/SPEC.md) | 0 | 98 | 18 | 176 | 33 | 325 |
| [11 图示语法·流程与图表](assets/11-diagrams-charts/SPEC.md) | 0 | 0 | 42 | 264 | 131 | 437 |
| [12 通用图标与 UI](assets/12-icons-ui/SPEC.md) | 0 | 0 | 98 | 0 | 0 | 98 |
| **合计** | 174 | 947 | 504 | 576 | 629 | **2830** |

## 三种形态

| format | 含义 | 素材数 | 占比 |
|---|---|---|---|
| `illustration` | 插画 | 1102 | 38.9% |
| `diagram` | 示意图表 | 1224 | 43.3% |
| `icon` | 图标（currentColor 可换肤） | 504 | 17.8% |

## 如何选择

- **教材 / 综述正文** → `classic`：线稿干净、平涂低饱和，缩放与黑白打印都稳定。
- **物种形态 / 需要标注引线** → `atlas`：带比例尺与引线标注，是全库占比最高的系列。
- **界面 / 图例 / 小尺寸** → `icon24`：24×24 网格、统一线宽，配 `currentColor` 换肤。
- **箭头 / 图表骨架 / 电路与流程符号** → `primitives`：跨学科通用构件。
- **设备框图 / 实验流程 / 安全标识** → `labflow`：强调流程走向与警示语义。
- 同一面板内不混用画风；插画与图标混排时统一线宽与字号下限（见 [CONTRIBUTING.md](CONTRIBUTING.md)）。

## 字段与闸门

- 图例字段：`assets/manifest.json` 的 `series_legend` 与 `format_legend`；每条素材条目含 `series`、`format`。
- 取值范围：series ∈ {`classic`, `atlas`, `icon24`, `primitives`, `labflow`}；format ∈ {`illustration`, `diagram`, `icon`}。
- `tools/check_repo.py` 会拒绝越界取值；画廊顶部过滤器按这两维筛选，搜索同时匹配中英文名称与 tags。

## 相关文档

- [README.md](README.md) / [README.en.md](README.en.md) — 总览、快速开始与 12 大类统计
- [README-SERIES.md](README-SERIES.md) / [README-SERIES.en.md](README-SERIES.en.md) — 五个画风系列与三种形态
- 各学科大类 SPEC：`assets/01..12-*/SPEC.md` 与 `SPEC.en.md`
- [CONTRIBUTING.md](CONTRIBUTING.md) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md) — 命名、SVG 硬性要求与质检闸门
- [DEPLOY.md](DEPLOY.md) / [DEPLOY.en.md](DEPLOY.en.md) — GitHub Pages 部署与发布后自检
- [SECURITY.md](SECURITY.md) / [SECURITY.en.md](SECURITY.en.md) — 漏洞私密报告渠道
- [CHANGELOG.md](CHANGELOG.md) / [CHANGELOG.en.md](CHANGELOG.en.md) — 按日期的变更记录
- [CITATION.cff](CITATION.cff) — 引用元数据；[NOTICE](NOTICE) / [NOTICE.en.md](NOTICE.en.md) — 许可与 AI 生成声明
