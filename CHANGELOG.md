# 变更记录

> 语言：中文 · [English](CHANGELOG.en.md)

本文件按日期记录主要变更，不按发布批次分组。

## 2026-12-16

- 完成全库复查修复：统一 2830 个素材的展示名、描述与根元数据，补全短描述并清理关键词残留；新增展示名唯一性、描述语言、SVG 与 manifest 一致性闸门。
- 许可文件整理为标准 MIT 正文，许可范围说明移入 `LICENSE.md`；GitHub 许可识别恢复为 MIT。
- 新增 QA 工作流，串联素材、站点、文档与中英文变体闸门及画廊测试；CI 依赖调整为兼容 Node 20 的 jsdom。
- 站点发布补齐各分类 SPEC 与部署文档，并校验发布产物的文档链接；部署说明区分整仓发布与精简产物体积。

## 2026-12-14

- 画廊重做：统一由生成器产出，新增搜索、筛选、收藏、批量下载、命令面板与亮暗主题。
- 素材全量修复：修复全库科学表达与绘制问题，强化命名、许可、字号、重叠、出画与可渲染性闸门。
- 文档体系重构：README、README-SERIES、12 类 SPEC、CONTRIBUTING、DEPLOY、NOTICE 与 CITATION 统一由生成器产出，中英文结构对等。
- 清理项目级发布标识与 Git 标签。

## 相关文档

- [README.md](README.md) / [README.en.md](README.en.md) — 总览、快速开始与 12 大类统计
- [README-SERIES.md](README-SERIES.md) / [README-SERIES.en.md](README-SERIES.en.md) — 五个画风系列与三种形态
- 各学科大类 SPEC：`assets/01..12-*/SPEC.md` 与 `SPEC.en.md`
- [CONTRIBUTING.md](CONTRIBUTING.md) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md) — 命名、SVG 硬性要求与质检闸门
- [DEPLOY.md](DEPLOY.md) / [DEPLOY.en.md](DEPLOY.en.md) — GitHub Pages 部署与发布后自检
- [SECURITY.md](SECURITY.md) / [SECURITY.en.md](SECURITY.en.md) — 漏洞私密报告渠道
- [CHANGELOG.md](CHANGELOG.md) / [CHANGELOG.en.md](CHANGELOG.en.md) — 按日期的变更记录
- [CITATION.cff](CITATION.cff) — 引用元数据；[NOTICE](NOTICE) / [NOTICE.en.md](NOTICE.en.md) — 许可与 AI 生成声明
