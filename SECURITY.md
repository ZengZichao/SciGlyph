# 安全策略

> 语言：中文 · [English](SECURITY.en.md)

## 报告漏洞

请使用 GitHub Security Advisories 的私密报告功能，不要通过公开 Issue、Pull Request 或 Discussions 披露未修复的问题：

1. 打开 <https://github.com/ZengZichao/SciGlyph/security/advisories>；
2. 选择 **Report a vulnerability**；
3. 在私密 advisory 中填写受影响路径、复现步骤、影响范围与建议修复（如有）。

本仓库不通过电子邮件收集漏洞报告。

## 适用范围

- **素材与画廊**：SVG 脚本注入、外部引用、内嵌位图、内容欺骗或误导性科学表达。
- **工具链**：`tools/**` 中的路径穿越、任意文件写入、命令执行与发布链路问题。
- **第三方依赖**：请注明依赖包名与受影响范围，并优先向对应上游项目报告。

## 处理流程

维护者会在私密 advisory 中确认与评估，协调修复和公开时间；修复合并后再公开细节。

## 相关文档

- [README.md](README.md) / [README.en.md](README.en.md) — 总览、快速开始与 12 大类统计
- [README-SERIES.md](README-SERIES.md) / [README-SERIES.en.md](README-SERIES.en.md) — 五个画风系列与三种形态
- 各学科大类 SPEC：`assets/01..12-*/SPEC.md` 与 `SPEC.en.md`
- [CONTRIBUTING.md](CONTRIBUTING.md) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md) — 命名、SVG 硬性要求与质检闸门
- [DEPLOY.md](DEPLOY.md) / [DEPLOY.en.md](DEPLOY.en.md) — GitHub Pages 部署与发布后自检
- [SECURITY.md](SECURITY.md) / [SECURITY.en.md](SECURITY.en.md) — 漏洞私密报告渠道
- [CHANGELOG.md](CHANGELOG.md) / [CHANGELOG.en.md](CHANGELOG.en.md) — 按日期的变更记录
- [CITATION.cff](CITATION.cff) — 引用元数据；[NOTICE](NOTICE) / [NOTICE.en.md](NOTICE.en.md) — 许可与 AI 生成声明
