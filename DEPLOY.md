# 部署到 GitHub Pages

**SciGlyph 的画廊是零构建静态站点：`index.html` 内联全部素材索引，缩略图按相对路径引用 `assets/…`，没有打包步骤，也没有后端。** Pages 只需把仓库文件原样发布出去。

> 语言：中文 · [English](DEPLOY.en.md)

## 目录

- [一、发布前自检](#一发布前自检)
- [二、开启 Pages（分支部署）](#二开启-pages分支部署)
- [三、可选：用 Actions 先跑闸门](#三可选用-actions-先跑闸门)
- [四、改了什么之后](#四改了什么之后)
- [五、访问控制与容量](#五访问控制与容量)
- [相关文档](#相关文档)

## 一、发布前自检

```bash
python3 tools/check_repo.py        # 素材与元数据总闸门
python3 tools/check_site.py        # 画廊索引与 assets/ 一一对应、页面自包含
python3 tools/build_site.py        # 装配发布产物到 site/
python3 -m http.server -d site 8000  # 本地预览
```

浏览器打开 <http://localhost:8000/> 核对与线上一致的效果。`site/` 是可重建产物，已在 `.gitignore` 中，不要提交。

> 直接双击 `index.html` 也能浏览与搜索；但 `check_site.py` 要求页面无 `fetch()`、无外部脚本与外链资源，若该项失败，说明 `index.html` 被手工改过，应回到 `tools/reorg/build_gallery.py` 重新生成后再发布。

## 二、开启 Pages（分支部署）

线上站点：<https://zengzichao.github.io/SciGlyph/>

当前采用**分支部署**（零构建，够用且最省事）：

1. 仓库 **Settings → Pages → Build and deployment**，Source 选 **Deploy from a branch**，分支 `main` / 目录 `/`。
2. 保存后 GitHub 构建 `main` 根目录，产物即 `index.html` + `assets/` + `preview/`。
3. 之后每次推送到 `main` 都会自动重新发布。

## 三、可选：用 Actions 先跑闸门

仓库当前**未内置**工作流文件。若希望部署前自动跑质检，可新建 `.github/workflows/pages.yml`，把 Pages 的 Source 改为 **GitHub Actions**，任一闸门失败即中止部署：

```yaml
name: Deploy gallery to Pages
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: true
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Quality gates
        run: |
          python3 tools/check_repo.py
          python3 tools/check_site.py
      - name: Assemble site
        run: python3 tools/build_site.py
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: site
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

注意：GitHub 规定经 API/令牌创建工作流文件需要 `workflow` 作用域，可用 `gh auth refresh -s workflow` 补授权，或直接在网页 *Add file → Create new file* 粘贴。启用前请先确认 `check_site.py` 通过（页面自包含是硬约束）。

## 四、改了什么之后

| 改了什么 | 需要重跑 |
|---|---|
| `assets/**` 里的 SVG | `python3 tools/check_repo.py` |
| manifest 的名称 / 描述 / 标签 / 画风 | `python3 tools/reorg/build_gallery.py` 重新生成 `index.html` |
| 新增或删除素材 | `build_gallery.py` + `check_site.py` |
| 分类、计数或画风变化 | `python3 tools/reorg/docs_gen.py`（文档与 `CITATION.cff`） |
| 准备发布 | `python3 tools/build_site.py`，或直接推送 `main`（分支部署） |

`index.html` 由 `tools/reorg/build_gallery.py` 生成，请勿手工编辑，否则下一次生成会覆盖你的改动。

## 五、访问控制与容量

- GitHub Pages 的项目站点是公开可访问的；免费版不支持给 Pages 加密码。
- 单站点软上限 1 GB、每月 100 GB 带宽；当前发布内容约 11.4 MB（2830 个主素材 + 260 个英文变体，共 3090 个 SVG，平均约 2.4 KB），远低于限制。
- 根目录 `.nojekyll` 让 Pages 跳过 Jekyll，避免下划线开头的路径被忽略；`build_site.py` 也会在 `site/` 写一份。

## 相关文档

- [README.md](README.md) / [README.en.md](README.en.md) — 总览、快速开始与 12 大类统计
- [README-SERIES.md](README-SERIES.md) / [README-SERIES.en.md](README-SERIES.en.md) — 五个画风系列与三种形态
- 各学科大类 SPEC：`assets/01..12-*/SPEC.md` 与 `SPEC.en.md`
- [CONTRIBUTING.md](CONTRIBUTING.md) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md) — 命名、SVG 硬性要求与质检闸门
- [DEPLOY.md](DEPLOY.md) / [DEPLOY.en.md](DEPLOY.en.md) — GitHub Pages 部署与发布后自检
- [CITATION.cff](CITATION.cff) — 引用元数据；[NOTICE](NOTICE) / [NOTICE.en.md](NOTICE.en.md) — 许可与 AI 生成声明
