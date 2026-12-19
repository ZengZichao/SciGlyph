# 贡献指南

**本库接受素材补充、质检修复与工具改进；所有改动都必须通过 `python3 tools/check_repo.py`。** 本文给出环境、结构、命名、SVG 硬性要求、闸门与提交流程。

> 语言：中文 · [English](CONTRIBUTING.en.md)

## 目录

- [一、环境](#一环境)
- [二、新增或修改素材](#二新增或修改素材)
- [三、结构与命名](#三结构与命名)
- [四、SVG 硬性要求](#四svg-硬性要求)
- [五、质检闸门](#五质检闸门)
- [六、提交与 PR](#六提交与-pr)
- [相关文档](#相关文档)

## 一、环境

- **Python 3**：全部质检闸门只用标准库，无第三方依赖。
- **可选渲染依赖**：`pip install -r requirements-dev.txt`（cairosvg / Pillow），仅 `tools/optional/` 的预览渲染工具需要；运行 `npm run previews` 重建预览图。
- **可选 Node**：Node ≥ 18 与 `npm i -D jsdom`，仅画廊交互测试（`tools/reorg/gallery.test.mjs`）需要。

## 二、新增或修改素材

1. 放入 `assets/<大类>/<子目录>/`；中文原图命名 `NNN-slug.svg`，序号取该子目录下一个未占用的三位数。
2. 含中文渲染文本的素材必须同时提交英文变体 `NNN-slug.en.svg`（可用 `python3 tools/derive_en_variants.py` 派生后人工润色）。
3. 更新所在子目录的 `manifest.json`：`name_zh`、`name_en`、`tags`（≥3）、`series`、`format`、`canvas` 必填。
4. 同步类别 `manifest.json` 与顶层 `assets/manifest.json` 的子目录/分类计数。
5. 运行 `python3 tools/check_repo.py`，必须全绿。
6. 若分类、计数或画风发生变化，运行 `python3 tools/reorg/docs_gen.py` 重新生成文档与 `CITATION.cff`。

## 三、结构与命名

| 对象 | 规则 |
|---|---|
| 大类目录 | `NNN-name/`：两位编号 + 小写 kebab-case，共 12 个 |
| 子目录 | 小写 kebab-case，每类 1–12 个 |
| 素材文件 | `NNN-slug.svg` / `NNN-slug.en.svg`，slug 全库唯一 |
| 序号 | 三位数（001 起），在同一子目录内连续、不跳号 |
| manifest 条目 | name_zh / name_en / tags(≥3) / series / format / canvas / license / license_uri / attribution |

## 四、SVG 硬性要求

- **零脚本、零外链、零内嵌位图**：不出现 `<script>`，不引用外部 `href`，不嵌 `<image>` 位图。
- **颜色**：一律字面 hex（或 `none` / `currentColor`），不用命名色、`rgb()` 或外部渐变引用。
- **字体**：中文版 `'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif`；英文版 `Inter,Helvetica,Arial,sans-serif`。
- **字号下限**：常规画布 7，微型图标 4；标签零重叠、文字不出画。
- **许可元数据**：每个文件内嵌 `data-license="CC-BY-4.0" data-copyright="ZengZichao"`。

## 五、质检闸门

| 命令 | 作用 |
|---|---|
| `python3 tools/check_repo.py` | 素材总闸门：结构、命名、序号、manifest 严格字段、SVG 安全、许可、CJK 字体链、字号下限、标签零重叠、文字出画、安全标志对称、zh-en 配对 |
| `python3 tools/check_site.py` | `index.html` 内联数据与 `assets/`、manifest 一一对应，且页面自包含 |
| `python3 tools/reorg/docs_gen.py --check` | 校验全部文档与生成器一致（无手工漂移） |
| `python3 tools/derive_en_variants.py --strict` | 校验 zh/en 双语覆盖完整 |
| `python3 tools/legibility.py` / `tools/fix_label_overlap.py --check` / `tools/fix_text_overflow.py` / `tools/check_symbol_symmetry.py` | 单项定位字号、重叠、出画与对称问题 |

## 六、提交与 PR

- 一次提交只做一件事；提交信息一行说明范围，例如 `assets(08): add 012-centrifuge`。
- PR 描述列出：改动范围、`check_repo.py` 结果、是否新增 `.en.svg`、是否重新生成文档。
- 新增素材请注明科学依据（教材、文献或标准），便于评审核对。
- **不要手工修改生成产物**：`index.html`、`site/`、`README*`、`assets/*/SPEC*`、`DEPLOY*`、`NOTICE*`、`SECURITY*`、`CHANGELOG*`、`CITATION.cff` 均由生成器产出，改生成器后重跑。

## 相关文档

- [README.md](README.md) / [README.en.md](README.en.md) — 总览、快速开始与 12 大类统计
- [README-SERIES.md](README-SERIES.md) / [README-SERIES.en.md](README-SERIES.en.md) — 五个画风系列与三种形态
- 各学科大类 SPEC：`assets/01..12-*/SPEC.md` 与 `SPEC.en.md`
- [CONTRIBUTING.md](CONTRIBUTING.md) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md) — 命名、SVG 硬性要求与质检闸门
- [DEPLOY.md](DEPLOY.md) / [DEPLOY.en.md](DEPLOY.en.md) — GitHub Pages 部署与发布后自检
- [SECURITY.md](SECURITY.md) / [SECURITY.en.md](SECURITY.en.md) — 漏洞私密报告渠道
- [CHANGELOG.md](CHANGELOG.md) / [CHANGELOG.en.md](CHANGELOG.en.md) — 按日期的变更记录
- [CITATION.cff](CITATION.cff) — 引用元数据；[NOTICE](NOTICE) / [NOTICE.en.md](NOTICE.en.md) — 许可与 AI 生成声明
