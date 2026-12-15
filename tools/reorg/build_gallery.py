# -*- coding: utf-8 -*-
"""构建根 index.html 唯一画廊（零构建 · 单文件 · 离线可用）。

数据源：assets 下各级 manifest（嵌入为 JS 常量，离线单文件可用）。
功能：全文搜索（zh/en/tags）+ 大类/系列/形态过滤 + 大类色板 + 排序 + 密度切换 +
收藏（localStorage）+ 多选批量下载 + 灯箱（缩放/平移/键盘导航）+ 命令面板 +
中英切换 + 亮暗主题（跟随系统 + 手动覆盖）+ 分页 + About/快捷键。

CSS 由 tools/gallery_theme.css() 注入；页面与脚本全部内联，无 CDN、无 fetch、
无外部字体，双击 file:// 或 GitHub Pages 子路径均可直接运行。

用法：python3 tools/reorg/build_gallery.py
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from gallery_theme import css  # noqa: E402

ASSETS = ROOT / "assets"

CATS = [
    ("01", "cells-microbes", "细胞与微生物", "Cells & Microbes"),
    ("02", "genetics-omics", "遗传与组学", "Genetics & Omics"),
    ("03", "metabolism-phenotype", "代谢与表型", "Metabolism & Phenotype"),
    ("04", "phylogeny-evolution", "系统发育与进化", "Phylogeny & Evolution"),
    ("05", "ecology-biotech", "生态与应用", "Ecology & Biotech"),
    ("06", "lab-methods", "实验方法", "Lab Methods"),
    ("07", "glassware-consumables", "器皿与耗材", "Glassware & Consumables"),
    ("08", "instruments-apparatus", "仪器与装置", "Instruments"),
    ("09", "safety-signage", "安全与标识", "Safety & Signage"),
    ("10", "figure-elements", "图版构件", "Figure Elements"),
    ("11", "diagrams-charts", "图表与流程", "Diagrams & Charts"),
    ("12", "icons-ui", "图标与 UI", "Icons & UI"),
]
SERIES_ZH = {"classic": "经典插画", "atlas": "图谱", "icon24": "24×24 图标",
             "primitives": "通用图元", "labflow": "实验室流程"}
SERIES_EN = {"classic": "Classic", "atlas": "Atlas", "icon24": "24×24 Icon",
             "primitives": "Primitives", "labflow": "LabFlow"}
PAGE = 120


def collect():
    items = []
    for catno, dirname, czh, cen in CATS:
        cm = json.loads((ASSETS / f"{catno}-{dirname}" / "manifest.json").read_text(encoding="utf-8"))
        for s in cm["subdirs"]:
            sm = json.loads((ASSETS / f"{catno}-{dirname}" / s["id"] / "manifest.json").read_text(encoding="utf-8"))
            for it in sm["items"]:
                en = it["file"].replace(".svg", ".en.svg") if it.get("en") else ""
                items.append({
                    "f": f"assets/{catno}-{dirname}/{s['id']}/{it['file']}",
                    "en": (f"assets/{catno}-{dirname}/{s['id']}/{en}" if en else ""),
                    "z": it["name_zh"], "e": it["name_en"],
                    "t": ",".join(it["tags"]),
                    "s": it["series"], "fm": it["format"],
                    "c": it["category"], "sd": s["id"],
                    "sdz": s["name_zh"], "sde": s["name_en"],
                })
    return items


I18N = {
    "title": {"zh": "SciGlyph · 绘图素材库", "en": "SciGlyph — Scientific Illustration Assets"},
    "ai_note": {"zh": "素材由 AI 辅助生成并经人工审查，使用前请自行核实科学准确性",
                "en": "AI-assisted assets, human-reviewed — verify scientific accuracy before use"},
    "search_ph": {"zh": "搜索名称、英文或标签…", "en": "Search names, English or tags…"},
    "all_cats": {"zh": "全部大类", "en": "All categories"},
    "all_series": {"zh": "全部系列", "en": "All series"},
    "all_fmt": {"zh": "全部形态", "en": "All formats"},
    "lang": {"zh": "EN", "en": "中文"},
    "theme_auto": {"zh": "跟随系统", "en": "System"},
    "theme_light": {"zh": "亮色", "en": "Light"},
    "theme_dark": {"zh": "暗色", "en": "Dark"},
    "empty": {"zh": "没有匹配的素材", "en": "No matching assets"},
    "empty_title": {"zh": "没有找到匹配的素材", "en": "No assets found"},
    "empty_hint": {"zh": "试试更短的关键词，或清除筛选条件。", "en": "Try a shorter keyword, or clear the filters."},
    "empty_fav": {"zh": "还没有收藏。把常看的素材点星标存起来吧。", "en": "No favorites yet — star assets to keep them close."},
    "clear_filters": {"zh": "清除筛选", "en": "Clear filters"},
    "prev": {"zh": "上一页", "en": "Prev"},
    "next": {"zh": "下一页", "en": "Next"},
    "fmt_illustration": {"zh": "插画", "en": "Illustration"},
    "fmt_diagram": {"zh": "示意图表", "en": "Diagram"},
    "fmt_icon": {"zh": "图标", "en": "Icon"},
    "close": {"zh": "关闭（Esc）", "en": "Close (Esc)"},
    "nav_about": {"zh": "关于", "en": "About"},
    "nav_fav": {"zh": "收藏", "en": "Favorites"},
    "nav_search": {"zh": "搜索素材", "en": "Search assets"},
    "hero_eyebrow": {"zh": "2,830 幅 · 12 个学科 · 开放许可",
                     "en": "2,830 assets · 12 disciplines · Open license"},
    "hero_t1": {"zh": "为科研绘图而生的", "en": "Scientific illustration"},
    "hero_t2": {"zh": "SVG 素材库", "en": "assets, ready to use."},
    "hero_sub": {"zh": "从细胞结构到仪器装置，从系统发育到图版构件——可检索、可预览、可下载，直接放进论文、海报与幻灯片。",
                 "en": "From cell structures to instruments, phylogenies to figure parts — searchable, previewable and ready for papers, posters and slides."},
    "stat_assets": {"zh": "主素材", "en": "Assets"},
    "stat_cats": {"zh": "学科大类", "en": "Disciplines"},
    "stat_en": {"zh": "英文变体", "en": "EN variants"},
    "stat_license": {"zh": "开放许可", "en": "License"},
    "browse": {"zh": "浏览素材", "en": "Browse assets"},
    "random": {"zh": "随机一幅", "en": "Surprise me"},
    "sort": {"zh": "排序", "en": "Sort"},
    "sort_default": {"zh": "默认顺序", "en": "Curated"},
    "sort_name": {"zh": "按名称", "en": "Name"},
    "sort_cat": {"zh": "按大类", "en": "Category"},
    "density": {"zh": "密度", "en": "Density"},
    "density_comfortable": {"zh": "舒适", "en": "Comfortable"},
    "density_compact": {"zh": "紧凑", "en": "Compact"},
    "view_all": {"zh": "全部素材", "en": "All assets"},
    "view_fav": {"zh": "仅看收藏", "en": "Favorites only"},
    "results": {"zh": "个素材", "en": "assets"},
    "active_filters": {"zh": "当前筛选", "en": "Active"},
    "download": {"zh": "下载 SVG", "en": "Download SVG"},
    "copy_path": {"zh": "复制路径", "en": "Copy path"},
    "favorite": {"zh": "收藏", "en": "Favorite"},
    "unfavorite": {"zh": "取消收藏", "en": "Unfavorite"},
    "select": {"zh": "选择", "en": "Select"},
    "category": {"zh": "大类", "en": "Category"},
    "series": {"zh": "系列", "en": "Series"},
    "format": {"zh": "形态", "en": "Format"},
    "section": {"zh": "子目录", "en": "Section"},
    "license": {"zh": "许可", "en": "License"},
    "tags": {"zh": "标签", "en": "Tags"},
    "related": {"zh": "同大类素材", "en": "More in this category"},
    "selected_n": {"zh": "已选 {n} 项", "en": "{n} selected"},
    "clear": {"zh": "清空", "en": "Clear"},
    "download_selected": {"zh": "下载所选", "en": "Download selected"},
    "about_pages": {"zh": "在线画廊", "en": "GitHub Pages"},
    "about_repo": {"zh": "开源仓库", "en": "GitHub"},
    "about_desc": {"zh": "面向科研绘图的开源 SVG 素材库：12 个学科大类、2,830 个主素材与 260 个英文文本变体。素材采用 CC BY 4.0，页面与工具采用 MIT。",
                   "en": "An open SVG library for scientific illustration: 12 disciplines, 2,830 assets and 260 English text variants. Assets CC BY 4.0; page and tools MIT."},
    "about_tech": {"zh": "单文件 · 零构建 · 无 CDN · 可离线", "en": "Single file · Zero build · No CDN · Offline"},
    "copy": {"zh": "复制", "en": "Copy"},
    "copied": {"zh": "已复制", "en": "Copied"},
    "open": {"zh": "打开", "en": "Open"},
    "shortcuts": {"zh": "快捷键", "en": "Shortcuts"},
    "sc_search": {"zh": "聚焦搜索", "en": "Focus search"},
    "sc_palette": {"zh": "命令面板", "en": "Command palette"},
    "sc_random": {"zh": "随机一幅", "en": "Random asset"},
    "sc_fav": {"zh": "收藏筛选", "en": "Favorites filter"},
    "sc_nav": {"zh": "灯箱前后翻页", "en": "Prev / next in lightbox"},
    "sc_zoom": {"zh": "灯箱缩放 / 复位", "en": "Zoom / reset in lightbox"},
    "sc_close": {"zh": "关闭弹层", "en": "Close overlay"},
    "palette_ph": {"zh": "输入命令或素材名称…", "en": "Type a command or asset name…"},
    "palette_actions": {"zh": "快捷操作", "en": "Actions"},
    "palette_assets": {"zh": "素材", "en": "Assets"},
    "palette_empty": {"zh": "没有匹配项", "en": "No matches"},
    "palette_theme": {"zh": "切换主题", "en": "Toggle theme"},
    "palette_lang": {"zh": "切换语言", "en": "Toggle language"},
    "palette_cat": {"zh": "跳转大类", "en": "Jump to category"},
    "toast_fav_added": {"zh": "已加入收藏", "en": "Added to favorites"},
    "toast_fav_removed": {"zh": "已取消收藏", "en": "Removed from favorites"},
    "toast_copied": {"zh": "已复制到剪贴板", "en": "Copied to clipboard"},
    "toast_copy_fail": {"zh": "复制失败，请手动选择", "en": "Copy failed — select manually"},
    "toast_dl": {"zh": "已开始下载 SVG", "en": "SVG download started"},
    "toast_batch": {"zh": "开始下载 {n} 个文件，浏览器可能询问是否允许多文件下载", "en": "Downloading {n} files — allow multiple downloads if prompted"},
    "toast_none": {"zh": "还没有选择素材", "en": "No assets selected"},
    "footer_note": {"zh": "面向论文、海报与课件的科研绘图素材；全部为矢量 SVG，可无损缩放。",
                    "en": "Scientific illustration assets for papers, posters and slides — all vector SVG, infinitely scalable."},
    "footer_tech": {"zh": "单文件画廊 · 零构建 · GitHub Pages 静态托管", "en": "Single-file gallery · Zero build · Static on GitHub Pages"},
}

HTML_TOP = """<!doctype html>
<html lang="zh-CN" data-theme="auto">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#F4F6F8">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0A0D11">
<meta name="description" content="SciGlyph — 科研绘图 SVG 素材库：12 个学科、2,830 个主素材，可检索、可预览、可下载。">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%2314171C'/%3E%3Ccircle cx='13' cy='16' r='6' fill='none' stroke='%23fff' stroke-width='2'/%3E%3Ccircle cx='19' cy='16' r='6' fill='none' stroke='%23fff' stroke-width='2'/%3E%3C/svg%3E">
<title>SciGlyph · 绘图素材库 · Scientific Illustration Assets</title>
<style>__CSS__</style>
</head>
<body>
<a class="skip" href="#main">跳到内容</a>

<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="#" aria-label="SciGlyph">
      <span class="brand-mark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="9.2" cy="12" r="5.1"/><circle cx="14.8" cy="12" r="5.1"/><circle cx="12" cy="12" r="1.15" fill="currentColor" stroke="none"/></svg></span>
      <span class="brand-name">SciGlyph</span>
      <span class="brand-sub" data-i18n="title">SciGlyph · 绘图素材库</span>
    </a>
    <div class="top-actions">
      <button class="btn" id="favFilter" type="button" aria-pressed="false" data-i18n-title="view_fav" title="仅看收藏">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.6l2.55 5.3 5.85.82-4.25 4.1 1.02 5.8L12 16.9l-5.17 2.72 1.02-5.8-4.25-4.1 5.85-.82z"/></svg>
        <span class="btn-label" id="favLabel" data-i18n="view_fav">仅看收藏</span>
        <span class="pill" id="favCount">0</span>
      </button>
      <button class="search-trigger" id="paletteBtn" type="button" aria-label="search">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.4"/><path d="M16.1 16.1L20.5 20.5"/></svg>
        <span class="st-label" data-i18n="nav_search">搜索素材</span>
        <span class="kbd">⌘K</span>
      </button>
      <button class="btn" id="lang" type="button" aria-label="language">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.4"/><path d="M3.7 12h16.6M12 3.6c2.5 2.5 3.8 5.4 3.8 8.4s-1.3 5.9-3.8 8.4c-2.5-2.5-3.8-5.4-3.8-8.4S9.5 6.1 12 3.6z"/></svg>
        <span class="btn-label" id="langText">EN</span>
      </button>
      <button class="btn" id="theme" type="button" data-mode="auto" aria-label="theme">
        <span class="theme-icons">
          <svg class="i-auto" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="8.2"/><path d="M12 3.8v16.4" /><path d="M12 3.8a8.2 8.2 0 0 1 0 16.4" fill="currentColor" stroke="none"/></svg>
          <svg class="i-light" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.4 5.4l1.6 1.6M17 17l1.6 1.6M18.6 5.4L17 7M7 17l-1.6 1.6"/></svg>
          <svg class="i-dark" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M20.2 14.6A8.6 8.6 0 1 1 9.4 3.8a6.9 6.9 0 0 0 10.8 10.8z"/></svg>
        </span>
        <span class="btn-label" id="themeText">跟随系统</span>
      </button>
      <button class="btn icon-btn" id="aboutBtn" type="button" aria-label="About" data-i18n-title="nav_about" title="关于">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.4"/><circle cx="12" cy="7.6" r="1.05" fill="currentColor" stroke="none"/></svg>
      </button>
    </div>
  </div>
</header>

<section class="hero">
  <div class="hero-inner">
    <div class="hero-copy">
      <p class="eyebrow" data-i18n="hero_eyebrow">2,830 幅 · 12 个学科 · 开放许可</p>
      <h1><span data-i18n="hero_t1">为科研绘图而生的</span><span class="grad" data-i18n="hero_t2">SVG 素材库</span></h1>
      <p class="lede" data-i18n="hero_sub">从细胞结构到仪器装置，从系统发育到图版构件——可检索、可预览、可下载，直接放进论文、海报与幻灯片。</p>
      <div class="hero-actions">
        <button class="action primary" id="browseBtn" type="button">
          <span data-i18n="browse">浏览素材</span>
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v15"/><path d="M6 13l6 6 6-6"/></svg>
        </button>
        <button class="action" id="randomBtn" type="button">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.2l1.9 5.4 5.4 1.9-5.4 1.9L12 17.8l-1.9-5.4L4.7 10.5l5.4-1.9z"/><path d="M19 15.2l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/></svg>
          <span data-i18n="random">随机一幅</span>
        </button>
      </div>
      <div class="hero-stats">
        <div><strong id="statAssets">2,830</strong><span data-i18n="stat_assets">主素材</span></div>
        <div><strong id="statCats">12</strong><span data-i18n="stat_cats">学科大类</span></div>
        <div><strong id="statEn">260</strong><span data-i18n="stat_en">英文变体</span></div>
        <div><strong>CC BY 4.0</strong><span data-i18n="stat_license">开放许可</span></div>
      </div>
      <p class="hero-note"><span data-i18n="ai_note">素材由 AI 辅助生成并经人工审查，使用前请自行核实科学准确性</span></p>
    </div>
    <div class="hero-art" aria-hidden="true">
      <div class="art-row" id="artRowA"></div>
      <div class="art-row b" id="artRowB"></div>
      <div class="art-row c" id="artRowC"></div>
    </div>
  </div>
</section>

<div class="filterbar">
  <div class="filter-inner">
    <div class="search-field" id="searchField">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.4"/><path d="M16.1 16.1L20.5 20.5"/></svg>
      <input id="q" type="search" data-i18n-ph="search_ph" aria-label="search" placeholder="搜索名称、英文或标签…" autocomplete="off">
      <button class="search-clear" id="clearQ" type="button" aria-label="clear">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
      </button>
      <span class="kbd search-kbd">/</span>
    </div>
    <div class="select"><select id="cat" aria-label="category"></select></div>
    <div class="select"><select id="ser" aria-label="series"></select></div>
    <div class="select"><select id="fmt" aria-label="format"></select></div>
  </div>
  <div class="chiprow" id="chiprow" aria-label="categories"></div>
</div>

<main class="main-area" id="main">
  <div class="resultbar">
    <div class="result-count"><span id="count">2830</span><span class="result-unit" data-i18n="results">个素材</span></div>
    <div class="result-tools">
      <label class="mini-select" title="sort"><select id="sort" aria-label="sort"></select></label>
      <button class="mini-btn" id="density" type="button" aria-pressed="false">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="3.5" y="3.5" width="7" height="7" rx="1.4"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.4"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.4"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.4"/></svg>
        <span id="densityText">舒适</span>
      </button>
    </div>
  </div>
  <div class="active-filters" id="activeFilters" hidden></div>
  <div class="grid" id="grid"></div>
  <div class="empty" id="empty" hidden>
    <div class="e-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8.5V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v2.5"/><path d="M4 8.5h16V18a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/><path d="M9.5 12.5h5"/></svg></div>
    <h3 data-i18n="empty_title">没有找到匹配的素材</h3>
    <p id="emptyHint" data-i18n="empty_hint">试试更短的关键词，或清除筛选条件。</p>
    <button class="action" id="emptyClear" type="button" data-i18n="clear_filters">清除筛选</button>
  </div>
  <nav class="pager" id="pager" aria-label="pagination"></nav>
</main>

<footer class="footer">
  <div class="footer-inner">
    <div>
      <div class="footer-brand"><span class="brand-mark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="9.2" cy="12" r="5.1"/><circle cx="14.8" cy="12" r="5.1"/><circle cx="12" cy="12" r="1.15" fill="currentColor" stroke="none"/></svg></span>SciGlyph</div>
      <p class="footer-note" data-i18n="footer_note">面向论文、海报与课件的科研绘图素材；全部为矢量 SVG，可无损缩放。</p>
    </div>
    <div>
      <div class="footer-links">
        <button class="btn" id="aboutBtn2" type="button" data-i18n="nav_about">关于</button>
        <button class="btn" id="openRepo" type="button" data-i18n="about_repo">开源仓库</button>
      </div>
      <p class="footer-legal"><span data-i18n="footer_tech">单文件画廊 · 零构建 · GitHub Pages 静态托管</span><span class="sep">·</span><span>CC BY 4.0 / MIT</span><span class="sep">·</span><span>ZengZichao</span></p>
    </div>
  </div>
</footer>
"""

HTML_BOTTOM = """
<!-- 灯箱 / Lightbox -->
<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="mname">
  <div class="lb-shell">
    <button class="close" id="mclose" type="button" aria-label="close" data-i18n-title="close" title="关闭（Esc）">&#215;</button>
    <div class="lb-stage" id="lbStage">
      <img id="mimg" alt="" draggable="false">
      <button class="lb-nav prev" id="mprev" type="button" aria-label="prev" data-i18n-title="prev" title="上一页">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>
      </button>
      <button class="lb-nav next" id="mnext" type="button" aria-label="next" data-i18n-title="next" title="下一页">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>
      </button>
      <div class="zoomctl">
        <button id="zoomOut" type="button" aria-label="zoom out"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.4"/><path d="M16.1 16.1L20.5 20.5M8 11h6"/></svg></button>
        <span class="zv" id="zoomVal">100%</span>
        <button id="zoomIn" type="button" aria-label="zoom in"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.4"/><path d="M16.1 16.1L20.5 20.5M8 11h6M11 8v6"/></svg></button>
        <button id="zoomReset" type="button" aria-label="zoom reset"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4v6h6"/><path d="M4.6 10A8 8 0 1 0 12 4"/></svg></button>
      </div>
    </div>
    <aside class="lb-info">
      <p class="lb-kicker" id="mcat"></p>
      <h2 class="lb-title" id="mname"></h2>
      <p class="lb-en" id="men"></p>
      <dl class="lb-meta" id="mmeta"></dl>
      <div class="lb-tags" id="mtags"></div>
      <p class="lb-rel-title" id="mrelTitle" data-i18n="related">同大类素材</p>
      <div class="lb-related" id="mrel"></div>
      <div class="lb-actions">
        <button class="action primary" id="mDl" type="button">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M4 20h16"/></svg>
          <span data-i18n="download">下载 SVG</span>
        </button>
        <button class="action" id="mCopy" type="button">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
          <span data-i18n="copy_path">复制路径</span>
        </button>
        <button class="action icon-only" id="mFav" type="button" aria-pressed="false" aria-label="favorite" data-i18n-title="favorite" title="收藏">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.6l2.55 5.3 5.85.82-4.25 4.1 1.02 5.8L12 16.9l-5.17 2.72 1.02-5.8-4.25-4.1 5.85-.82z"/></svg>
        </button>
      </div>
      <p class="lb-path" id="mcap"></p>
    </aside>
  </div>
</div>

<!-- 关于 / About -->
<div class="modal" id="aboutModal" role="dialog" aria-modal="true" aria-labelledby="aboutTitle">
  <div class="about-shell">
    <button class="close" id="aboutClose" type="button" aria-label="close" data-i18n-title="close" title="关闭（Esc）">&#215;</button>
    <div class="about-logo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="9.2" cy="12" r="5.1"/><circle cx="14.8" cy="12" r="5.1"/><circle cx="12" cy="12" r="1.15" fill="currentColor" stroke="none"/></svg></div>
    <h2 class="about-title" id="aboutTitle">SciGlyph</h2>
    <p class="about-sub">Scientific Illustration Assets</p>
    <p class="about-lead" data-i18n="about_desc">面向科研绘图的开源 SVG 素材库：12 个学科大类、2,830 个主素材与 260 个英文文本变体。素材采用 CC BY 4.0，页面与工具采用 MIT。</p>
    <div class="about-row">
      <span class="about-label" data-i18n="about_pages">在线画廊</span>
      <span class="about-url">zengzichao.github.io/SciGlyph</span>
      <button class="mini" id="aboutCopy" type="button" aria-label="copy" data-i18n-title="copy" title="复制">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
      </button>
      <button class="mini" id="aboutOpen" type="button" aria-label="open" data-i18n-title="open" title="打开">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M20 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h5"/></svg>
      </button>
    </div>
    <div class="about-row">
      <span class="about-label" data-i18n="about_repo">开源仓库</span>
      <span class="about-url">github.com/ZengZichao/SciGlyph</span>
      <button class="mini" id="aboutRepoOpen" type="button" aria-label="open" data-i18n-title="open" title="打开">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M20 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h5"/></svg>
      </button>
    </div>
    <div class="about-chips">
      <span>CC BY 4.0</span><span>MIT</span><span data-i18n="about_tech">单文件 · 零构建 · 无 CDN · 可离线</span>
    </div>
    <div class="about-keys">
      <span class="k"><kbd>/</kbd><span data-i18n="sc_search">聚焦搜索</span></span>
      <span class="k"><kbd>⌘K</kbd><span data-i18n="sc_palette">命令面板</span></span>
      <span class="k"><kbd>R</kbd><span data-i18n="sc_random">随机一幅</span></span>
      <span class="k"><kbd>F</kbd><span data-i18n="sc_fav">收藏筛选</span></span>
      <span class="k"><kbd>←</kbd><kbd>→</kbd><span data-i18n="sc_nav">灯箱前后翻页</span></span>
      <span class="k"><kbd>+</kbd><kbd>−</kbd><span data-i18n="sc_zoom">灯箱缩放 / 复位</span></span>
      <span class="k"><kbd>Esc</kbd><span data-i18n="sc_close">关闭弹层</span></span>
    </div>
    <p class="about-foot">SciGlyph &middot; ZengZichao &middot; 2026</p>
  </div>
</div>

<!-- 命令面板 / Command palette -->
<div class="palette" id="palette" role="dialog" aria-modal="true" aria-label="command">
  <div class="palette-panel">
    <div class="palette-search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.4"/><path d="M16.1 16.1L20.5 20.5"/></svg>
      <input id="palQ" type="text" data-i18n-ph="palette_ph" placeholder="输入命令或素材名称…" autocomplete="off" aria-label="command">
      <span class="kbd">Esc</span>
    </div>
    <div class="palette-list" id="palList"></div>
  </div>
</div>

<!-- 多选下载条 -->
<div class="fab-bar" id="fab" role="toolbar" aria-label="batch">
  <span class="fab-count" id="fabCount">0</span>
  <button class="fab-btn ghost" id="fabClear" type="button" data-i18n="clear">清空</button>
  <button class="fab-btn primary" id="fabDl" type="button">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M4 20h16"/></svg>
    <span data-i18n="download_selected">下载所选</span>
  </button>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>
<button class="to-top" id="toTop" type="button" aria-label="top">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20V5"/><path d="M6 11l6-6 6 6"/></svg>
</button>
"""

JS_CORE = r"""
const PAGES_URL = "https://zengzichao.github.io/SciGlyph/";
const REPO_URL = "https://github.com/ZengZichao/SciGlyph";
const IDX = new Map(DATA.map((it, i) => [it, i]));
const CAT_MAP = new Map(CATS.map(c => [c.id, c]));
const SVG = {
  star: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.6l2.55 5.3 5.85.82-4.25 4.1 1.02 5.8L12 16.9l-5.17 2.72 1.02-5.8-4.25-4.1 5.85-.82z"/></svg>',
  download: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M4 20h16"/></svg>',
  select: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="4.5" y="4.5" width="15" height="15" rx="3.6"/></svg>',
  search: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.4"/><path d="M16.1 16.1L20.5 20.5"/></svg>',
  category: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/></svg>',
  shuffle: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 3h5v5"/><path d="M4 20L21 3"/><path d="M21 16v5h-5"/><path d="M15 15l6 6"/><path d="M4 4l5 5"/></svg>',
  theme: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.2"/><path d="M12 3.8v16.4"/><path d="M12 3.8a8.2 8.2 0 0 1 0 16.4" fill="currentColor" stroke="none"/></svg>',
  lang: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.4"/><path d="M3.7 12h16.6M12 3.6c2.5 2.5 3.8 5.4 3.8 8.4s-1.3 5.9-3.8 8.4c-2.5-2.5-3.8-5.4-3.8-8.4S9.5 6.1 12 3.6z"/></svg>',
  info: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.4"/><circle cx="12" cy="7.6" r="1.05" fill="currentColor" stroke="none"/></svg>',
  clear: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h16"/><path d="M9 7V4h6v3"/><path d="M6 7l1 13h10l1-13"/></svg>'
};
const store = (() => {
  try {
    const ls = window.localStorage;
    const probe = "__sciglyph_probe__";
    ls.setItem(probe, "1");
    ls.removeItem(probe);
    return {
      getItem: k => { try { return ls.getItem(k); } catch (e) { return null; } },
      setItem: (k, v) => { try { ls.setItem(k, v); } catch (e) {} }
    };
  } catch (e) {
    const m = {};
    return { getItem: k => (k in m ? m[k] : null), setItem: (k, v) => { m[k] = String(v); } };
  }
})();
function readStore(key) { try { return JSON.parse(store.getItem(key) || "null"); } catch (e) { return null; } }
let lang = store.getItem("gal-lang") === "en" ? "en" : "zh";
let theme = ["auto", "light", "dark"].includes(store.getItem("gal-theme")) ? store.getItem("gal-theme") : "auto";
let sortKey = ["default", "name", "cat"].includes(store.getItem("gal-sort")) ? store.getItem("gal-sort") : "default";
let density = store.getItem("gal-density") === "compact" ? "compact" : "comfortable";
let favSet = new Set((readStore("gal-favs") || []).filter(x => typeof x === "string"));
let selectedSet = new Set();
let favOnly = false;
let page = 1;
let currentList = [];
let modalList = [];
let modalPos = 0;
let lastFocus = null;
let toastTimer = 0;
let palItems = [];
let palSel = 0;
let lbZoom = 1, lbX = 0, lbY = 0, lbDrag = null;

const $ = id => document.getElementById(id);
const t = k => (I18N[k] && I18N[k][lang]) || "";
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

function srcOf(it) { return lang === "en" && it.en ? it.en : it.f; }
function catName(id) { const c = CAT_MAP.get(id); return c ? (lang === "zh" ? c.zh : c.en) : id; }
function fmtName(fm) { return t("fmt_" + fm) || fm; }
function seriesName(s) { return (SERIES[lang] && SERIES[lang][s]) || s; }

function updateStats() {
  $("statAssets").textContent = DATA.length.toLocaleString(lang === "zh" ? "zh-CN" : "en-US");
  $("statCats").textContent = String(CATS.length);
  $("statEn").textContent = String(DATA.filter(it => it.en).length);
}

function updateThemeBtn() {
  const key = theme === "auto" ? "theme_auto" : theme === "light" ? "theme_light" : "theme_dark";
  $("themeText").textContent = t(key);
  $("theme").dataset.mode = theme;
  $("theme").setAttribute("aria-label", t(key));
  document.documentElement.dataset.theme = theme;
}

function applyI18n() {
  document.documentElement.lang = lang === "zh" ? "zh-CN" : "en";
  document.querySelectorAll("[data-i18n]").forEach(el => { const v = t(el.dataset.i18n); if (v) el.textContent = v; });
  document.querySelectorAll("[data-i18n-ph]").forEach(el => { const v = t(el.dataset.i18nPh); if (v) el.placeholder = v; });
  document.querySelectorAll("[data-i18n-title]").forEach(el => { const v = t(el.dataset.i18nTitle); if (v) el.title = v; });
  $("langText").textContent = t("lang");
  updateThemeBtn();
  updateStats();

  $("cat").innerHTML = [`<option value="">${esc(t("all_cats"))}</option>`]
    .concat(CATS.map(c => `<option value="${c.id}">${esc(lang === "zh" ? c.zh : c.en)}</option>`)).join("");
  $("cat").value = window._cat || "";
  $("ser").innerHTML = [`<option value="">${esc(t("all_series"))}</option>`]
    .concat(Object.keys(SERIES.zh).map(k => `<option value="${k}">${esc(lang === "zh" ? SERIES.zh[k] : SERIES.en[k])}</option>`)).join("");
  $("ser").value = window._ser || "";
  $("fmt").innerHTML = [`<option value="">${esc(t("all_fmt"))}</option>`,
    `<option value="illustration">${esc(t("fmt_illustration"))}</option>`,
    `<option value="diagram">${esc(t("fmt_diagram"))}</option>`,
    `<option value="icon">${esc(t("fmt_icon"))}</option>`].join("");
  $("fmt").value = window._fmt || "";
  $("sort").innerHTML = ["default", "name", "cat"].map(k => `<option value="${k}">${esc(t("sort_" + k))}</option>`).join("");
  $("sort").value = sortKey;
  $("favLabel").textContent = favOnly ? t("view_all") : t("view_fav");
  $("favFilter").setAttribute("aria-pressed", String(favOnly));
  $("densityText").textContent = density === "compact" ? t("density_compact") : t("density_comfortable");
  $("density").setAttribute("aria-pressed", String(density === "compact"));
  $("cat").setAttribute("aria-label", t("category"));
  $("ser").setAttribute("aria-label", t("series"));
  $("fmt").setAttribute("aria-label", t("format"));
  $("sort").setAttribute("aria-label", t("sort"));
  $("paletteBtn").setAttribute("aria-label", t("nav_search"));
  $("q").setAttribute("aria-label", t("nav_search"));
  $("favFilter").setAttribute("aria-label", favOnly ? t("view_all") : t("view_fav"));
  if ($("modal").classList.contains("open") && modalList[modalPos]) showModal();
  document.title = lang === "zh" ? "SciGlyph · 绘图素材库 · Scientific Illustration Assets" : "SciGlyph — Scientific Illustration Assets · 绘图素材库";
}

function sortList(arr) {
  const out = arr.slice();
  if (sortKey === "name") {
    out.sort((a, b) => (lang === "zh" ? a.z : a.e).localeCompare(lang === "zh" ? b.z : b.e, lang === "zh" ? "zh-CN" : "en"));
  } else if (sortKey === "cat") {
    out.sort((a, b) => a.c.localeCompare(b.c) || a.z.localeCompare(b.z, "zh-CN"));
  }
  return out;
}

function filtered() {
  const q = $("q").value.trim().toLowerCase();
  const cat = $("cat").value, ser = $("ser").value, fmt = $("fmt").value;
  let arr = DATA.filter(it =>
    (!cat || it.c === cat) && (!ser || it.s === ser) && (!fmt || it.fm === fmt) &&
    (!q || it.z.toLowerCase().includes(q) || it.e.toLowerCase().includes(q) || it.t.toLowerCase().includes(q)));
  if (favOnly) arr = arr.filter(it => favSet.has(it.f));
  return sortList(arr);
}

function cardHTML(it) {
  const idx = IDX.get(it);
  const name = lang === "zh" ? it.z : it.e;
  const sd = lang === "zh" ? it.sdz : it.sde;
  const alt = `${name} — ${sd}`;
  const sel = selectedSet.has(idx);
  const fav = favSet.has(it.f);
  const catno = it.c.slice(0, 2);
  return `<figure class="card${sel ? " selected" : ""}" data-i="${idx}" data-cat="${catno}" tabindex="0" role="button" aria-label="${esc(alt)}">
    <div class="thumb">
      <span class="card-idx">#${String(idx + 1).padStart(4, "0")}</span>
      <div class="card-actions">
        <button class="mini${fav ? " is-on" : ""}" data-fav="${idx}" type="button" aria-pressed="${fav}" title="${esc(t("favorite"))}" aria-label="${esc(t("favorite"))}">${SVG.star}</button>
        <button class="mini" data-dl="${idx}" type="button" title="${esc(t("download"))}" aria-label="${esc(t("download"))}">${SVG.download}</button>
        <button class="mini${sel ? " is-on" : ""}" data-sel="${idx}" type="button" role="checkbox" aria-checked="${sel}" title="${esc(t("select"))}" aria-label="${esc(t("select"))}">${SVG.select}</button>
      </div>
      <img loading="lazy" src="${esc(srcOf(it))}" alt="${esc(alt)}">
    </div>
    <figcaption class="card-body">
      <span class="name">${esc(name)}</span>
      <span class="sub"><span class="dot"></span>${esc(seriesName(it.s))} · ${esc(sd)}</span>
    </figcaption>
  </figure>`;
}

function renderChips() {
  const cur = $("cat").value;
  const counts = {};
  DATA.forEach(it => { counts[it.c] = (counts[it.c] || 0) + 1; });
  const all = `<button class="chip${cur ? "" : " active"}" data-chip="" type="button"><span class="dot"></span>${esc(t("all_cats"))}<span class="n">${DATA.length}</span></button>`;
  const rest = CATS.map(c => {
    const n = counts[c.id] || 0;
    return `<button class="chip${cur === c.id ? " active" : ""}" data-chip="${c.id}" data-cat="${c.id.slice(0, 2)}" type="button"><span class="dot"></span>${esc(lang === "zh" ? c.zh : c.en)}<span class="n">${n}</span></button>`;
  }).join("");
  $("chiprow").innerHTML = all + rest;
}

function renderPager(total) {
  const pages = Math.max(1, Math.ceil(total / PAGE));
  const box = $("pager");
  if (pages <= 1) { box.innerHTML = ""; return; }
  const out = [`<button data-pg="${page - 1}" ${page <= 1 ? "disabled" : ""} aria-label="${esc(t("prev"))}">&#8249;</button>`];
  const nums = new Set([1, pages, page, page - 1, page + 1]);
  for (let i = Math.max(1, page - 2); i <= Math.min(pages, page + 2); i++) nums.add(i);
  const sorted = [...nums].filter(n => n >= 1 && n <= pages).sort((a, b) => a - b);
  let prev = 0;
  sorted.forEach(n => {
    if (prev && n - prev > 1) out.push('<span class="gap">…</span>');
    out.push(`<button data-pg="${n}" aria-current="${n === page}">${n}</button>`);
    prev = n;
  });
  out.push(`<button data-pg="${page + 1}" ${page >= pages ? "disabled" : ""} aria-label="${esc(t("next"))}">&#8250;</button>`);
  out.push(`<span class="pageinfo">${page} / ${pages}</span>`);
  box.innerHTML = out.join("");
}

function renderActiveFilters() {
  const q = $("q").value.trim();
  const cat = $("cat").value, ser = $("ser").value, fmt = $("fmt").value;
  const out = [];
  if (q) out.push(["q", "“" + q + "”"]);
  if (cat) out.push(["cat", catName(cat)]);
  if (ser) out.push(["ser", seriesName(ser)]);
  if (fmt) out.push(["fmt", fmtName(fmt)]);
  if (favOnly) out.push(["fav", t("view_fav")]);
  const box = $("activeFilters");
  if (!out.length) { box.hidden = true; box.innerHTML = ""; return; }
  box.hidden = false;
  box.innerHTML = `<span class="af-label">${esc(t("active_filters"))}</span>` + out.map(([k, label]) =>
    `<span class="af-chip">${esc(label)}<button type="button" data-rm="${k}" aria-label="${esc(t("clear"))}">&#215;</button></span>`).join("");
}

function updateFavCount() { $("favCount").textContent = String(favSet.size); }

function updateFab() {
  const n = selectedSet.size;
  $("fabCount").textContent = t("selected_n").replace("{n}", n);
  $("fab").classList.toggle("visible", n > 0);
}

function render() {
  const items = filtered();
  currentList = items;
  const pages = Math.max(1, Math.ceil(items.length / PAGE));
  if (page > pages) page = pages;
  const slice = items.slice((page - 1) * PAGE, page * PAGE);
  $("grid").classList.toggle("compact", density === "compact");
  $("grid").innerHTML = slice.map(cardHTML).join("");
  $("grid").style.display = items.length ? "" : "none";
  $("empty").hidden = items.length > 0;
  $("emptyHint").textContent = favOnly && favSet.size === 0 ? t("empty_fav") : t("empty_hint");
  $("count").textContent = String(items.length);
  renderChips();
  renderPager(items.length);
  renderActiveFilters();
  updateFavCount();
  updateFab();
  markLoaded();
}

function markLoaded() {
  document.querySelectorAll("#grid .thumb img").forEach(img => {
    if (img.complete && img.naturalWidth > 0) img.classList.add("loaded");
  });
}

function selectCat(id) {
  $("cat").value = id;
  window._cat = id;
  page = 1;
  render();
}

function setFavOnly(v) {
  favOnly = v;
  $("favFilter").setAttribute("aria-pressed", String(v));
  $("favFilter").setAttribute("aria-label", v ? t("view_all") : t("view_fav"));
  $("favLabel").textContent = v ? t("view_all") : t("view_fav");
  page = 1;
  render();
}

function clearFilters() {
  $("q").value = "";
  window._q = "";
  ["cat", "ser", "fmt"].forEach(id => { window["_" + id] = ""; $(id).value = ""; });
  favOnly = false;
  page = 1;
  applyI18n();
  render();
}

function toast(msg) {
  const el = $("toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove("show"), 2400);
}

function fileName(it) {
  const base = (lang === "zh" ? it.z : it.e) || ("sciglyph-" + (IDX.get(it) + 1));
  return base.replace(/[\\/:*?"<>|]+/g, "_").trim() || "sciglyph";
}

function saveSVG(it) {
  if (!it) return;
  const a = document.createElement("a");
  a.href = srcOf(it);
  a.download = fileName(it) + ".svg";
  a.rel = "noopener";
  document.body.appendChild(a);
  a.click();
  a.remove();
}

function saveSelected() {
  const list = [...selectedSet];
  if (!list.length) { toast(t("toast_none")); return; }
  toast(t("toast_batch").replace("{n}", list.length));
  let i = 0;
  const tick = () => {
    if (i >= list.length) return;
    saveSVG(DATA[list[i++]]);
    setTimeout(tick, 180);
  };
  tick();
}

function fallbackCopy(s) {
  try {
    const ta = document.createElement("textarea");
    ta.value = s;
    ta.setAttribute("readonly", "");
    ta.style.cssText = "position:fixed;top:-1000px;left:-1000px;opacity:0";
    document.body.appendChild(ta);
    ta.select();
    const ok = document.execCommand && document.execCommand("copy");
    ta.remove();
    return !!ok;
  } catch (e) { return false; }
}

function copyText(s) {
  return new Promise(resolve => {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(s).then(() => resolve(true)).catch(() => resolve(fallbackCopy(s)));
    } else {
      resolve(fallbackCopy(s));
    }
  });
}

function buildHeroArt() {
  const pick = (series, off) => CATS.map((c, i) => {
    const arr = DATA.filter(it => it.c === c.id && it.s === series);
    if (arr.length) return arr[(i + off) % arr.length];
    const all = DATA.filter(it => it.c === c.id);
    return all[(i * 3 + off) % all.length];
  }).filter(Boolean);
  const fill = (id, list) => {
    const el = $(id);
    if (!el) return;
    const set = list.map(it => `<div class="art-tile"><img src="${esc(it.f)}" alt="" loading="lazy"></div>`).join("");
    el.innerHTML = set + set;
  };
  fill("artRowA", pick("classic", 0));
  fill("artRowB", pick("atlas", 1));
  fill("artRowC", pick("primitives", 2));
}
"""

JS_UI = r"""
function randomPick() {
  const pool = filtered();
  const arr = pool.length ? pool : DATA;
  if (!arr.length) return;
  const it = arr[Math.floor(Math.random() * arr.length)];
  openModal(IDX.get(it));
}

function showModal() {
  const it = modalList[modalPos];
  if (!it) return;
  const name = lang === "zh" ? it.z : it.e;
  const other = lang === "zh" ? it.e : it.z;
  $("mimg").src = srcOf(it);
  $("mimg").alt = name;
  $("mcat").textContent = catName(it.c);
  $("mcat").dataset.cat = it.c.slice(0, 2);
  $("mname").textContent = name;
  $("men").textContent = other && other !== name ? other : "";
  $("mmeta").innerHTML = [
    [t("category"), catName(it.c)],
    [t("series"), seriesName(it.s)],
    [t("format"), fmtName(it.fm)],
    [t("section"), lang === "zh" ? it.sdz : it.sde],
    [t("license"), "CC BY 4.0"]
  ].map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("");
  const tags = (it.t || "").split(",").filter(Boolean).slice(0, 12);
  $("mtags").innerHTML = tags.map(tag => `<span class="tag">${esc(tag)}</span>`).join("");
  const siblings = DATA.filter(x => x.c === it.c);
  const at = siblings.findIndex(x => x.f === it.f);
  const rel = [1, 2, 3].map(k => siblings[(at + k) % siblings.length]).filter(x => x && x.f !== it.f);
  $("mrel").innerHTML = rel.map(x => `<button class="rel" type="button" data-rel="${IDX.get(x)}"><img src="${esc(x.f)}" alt=""><span>${esc(lang === "zh" ? x.z : x.e)}</span></button>`).join("");
  $("mrel").hidden = !rel.length;
  $("mrelTitle").hidden = !rel.length;
  $("mcap").textContent = it.f;
  resetZoom();
  updateModalFav();
}

function openRelated(idx) {
  const it = DATA[idx];
  if (!it) return;
  const siblings = DATA.filter(x => x.c === it.c);
  modalList = siblings;
  modalPos = siblings.findIndex(x => x.f === it.f);
  if (modalPos < 0) { modalList = [it]; modalPos = 0; }
  showModal();
}

function updateModalFav() {
  const it = modalList[modalPos];
  if (!it) return;
  const on = favSet.has(it.f);
  const btn = $("mFav");
  btn.classList.toggle("is-on", on);
  btn.setAttribute("aria-pressed", String(on));
  btn.title = on ? t("unfavorite") : t("favorite");
  btn.setAttribute("aria-label", btn.title);
}

function openModal(idx) {
  const it = DATA[idx];
  if (!it) return;
  const inList = currentList.some(x => IDX.get(x) === idx);
  modalList = inList ? currentList : [it];
  modalPos = modalList.findIndex(x => IDX.get(x) === idx);
  if (modalPos < 0) { modalList = [it]; modalPos = 0; }
  showModal();
  lastFocus = document.activeElement;
  $("modal").classList.add("open");
  document.body.classList.add("lock");
  setTimeout(() => $("mclose").focus(), 0);
}

function closeModal() {
  $("modal").classList.remove("open");
  if (!$("aboutModal").classList.contains("open") && !$("palette").classList.contains("open")) document.body.classList.remove("lock");
  resetZoom();
  if (lastFocus && lastFocus.focus) lastFocus.focus();
}

function stepModal(d) {
  if (!$("modal").classList.contains("open") || !modalList.length) return;
  modalPos = (modalPos + d + modalList.length) % modalList.length;
  showModal();
}

function applyZoom() {
  $("mimg").style.transform = `translate(${lbX}px, ${lbY}px) scale(${lbZoom})`;
  $("zoomVal").textContent = Math.round(lbZoom * 100) + "%";
  $("lbStage").classList.toggle("zoomed", lbZoom > 1.001);
}
function setZoom(z) {
  lbZoom = Math.min(5, Math.max(1, z));
  if (lbZoom <= 1.001) { lbX = 0; lbY = 0; }
  applyZoom();
}
function resetZoom() { lbZoom = 1; lbX = 0; lbY = 0; applyZoom(); }

function openAbout() {
  lastFocus = document.activeElement;
  $("aboutModal").classList.add("open");
  document.body.classList.add("lock");
  setTimeout(() => $("aboutClose").focus(), 0);
}
function closeAbout() {
  $("aboutModal").classList.remove("open");
  if (!$("modal").classList.contains("open") && !$("palette").classList.contains("open")) document.body.classList.remove("lock");
  if (lastFocus && lastFocus.focus) lastFocus.focus();
}

function toggleFav(idx) {
  const it = DATA[idx];
  if (!it) return;
  if (favSet.has(it.f)) { favSet.delete(it.f); toast(t("toast_fav_removed")); }
  else { favSet.add(it.f); toast(t("toast_fav_added")); }
  store.setItem("gal-favs", JSON.stringify([...favSet]));
  updateFavCount();
  updateFavButtons();
  updateModalFav();
  if (favOnly) render();
}

function updateFavButtons() {
  document.querySelectorAll("[data-fav]").forEach(btn => {
    const idx = +btn.dataset.fav;
    const on = DATA[idx] && favSet.has(DATA[idx].f);
    btn.classList.toggle("is-on", !!on);
    btn.setAttribute("aria-pressed", String(!!on));
  });
}

function toggleSel(idx) {
  if (selectedSet.has(idx)) selectedSet.delete(idx); else selectedSet.add(idx);
  const on = selectedSet.has(idx);
  document.querySelectorAll(`[data-sel="${idx}"]`).forEach(btn => {
    btn.classList.toggle("is-on", on);
    btn.setAttribute("aria-checked", String(on));
  });
  const card = document.querySelector(`.card[data-i="${idx}"]`);
  if (card) card.classList.toggle("selected", on);
  updateFab();
}

function removeFilter(k) {
  if (k === "q") { $("q").value = ""; window._q = ""; syncSearch(); }
  else if (k === "fav") { setFavOnly(false); return; }
  else { window["_" + k] = ""; $(k).value = ""; }
  page = 1;
  render();
}

function syncSearch() { $("searchField").classList.toggle("has-value", $("q").value.length > 0); }

function paletteActions() {
  return [
    { label: t("palette_theme"), hint: t("theme_" + theme), icon: SVG.theme, run: () => $("theme").click() },
    { label: t("palette_lang"), hint: lang === "zh" ? "EN" : "中文", icon: SVG.lang, run: () => $("lang").click() },
    { label: t("view_fav"), hint: String(favSet.size), icon: SVG.star, run: () => setFavOnly(true) },
    { label: t("random"), hint: "R", icon: SVG.shuffle, run: randomPick },
    { label: t("clear_filters"), hint: "Esc", icon: SVG.clear, run: clearFilters },
    { label: t("nav_about"), hint: "?", icon: SVG.info, run: openAbout }
  ].concat(CATS.map(c => ({
    label: lang === "zh" ? c.zh : c.en,
    hint: t("palette_cat"),
    icon: SVG.category,
    run: () => { selectCat(c.id); if ($("main").scrollIntoView) $("main").scrollIntoView({ behavior: "smooth", block: "start" }); }
  })));
}

function renderPalette(q) {
  const qq = q.trim().toLowerCase();
  const acts = paletteActions().filter(a => !qq || a.label.toLowerCase().includes(qq) || (a.hint || "").toLowerCase().includes(qq));
  const assets = qq ? DATA.filter(it => it.z.toLowerCase().includes(qq) || it.e.toLowerCase().includes(qq) || it.t.toLowerCase().includes(qq)).slice(0, 8) : [];
  palItems = [];
  let html = "";
  if (acts.length) {
    html += `<div class="pal-section">${esc(t("palette_actions"))}</div>`;
    html += acts.map(a => {
      const i = palItems.push(a) - 1;
      return `<button class="pal-item" type="button" data-pal="${i}"><span class="pi-ico">${a.icon || SVG.category}</span><span class="pi-label">${esc(a.label)}</span><span class="pi-hint">${esc(a.hint || "")}</span></button>`;
    }).join("");
  }
  if (assets.length) {
    html += `<div class="pal-section">${esc(t("palette_assets"))}</div>`;
    html += assets.map(it => {
      const i = palItems.push({ label: lang === "zh" ? it.z : it.e, hint: catName(it.c), run: () => openModal(IDX.get(it)) }) - 1;
      return `<button class="pal-item" type="button" data-pal="${i}"><span class="pi-ico">${SVG.search}</span><span class="pi-label">${esc(lang === "zh" ? it.z : it.e)}</span><span class="pi-hint">${esc(catName(it.c))}</span></button>`;
    }).join("");
  }
  if (!html) html = `<p class="pal-empty">${esc(t("palette_empty"))}</p>`;
  $("palList").innerHTML = html;
  palSel = 0;
  updatePalActive();
}

function updatePalActive() {
  $("palList").querySelectorAll("[data-pal]").forEach((el, i) => el.classList.toggle("active", i === palSel));
}
function movePal(d) {
  const n = palItems.length;
  if (!n) return;
  palSel = (palSel + d + n) % n;
  updatePalActive();
}
function runPalette(i) {
  const item = palItems[i];
  if (!item) return;
  closePalette();
  item.run();
}
function openPalette() {
  lastFocus = document.activeElement;
  $("palette").classList.add("open");
  document.body.classList.add("lock");
  $("palQ").value = "";
  renderPalette("");
  setTimeout(() => $("palQ").focus(), 0);
}
function closePalette() {
  $("palette").classList.remove("open");
  if (!$("modal").classList.contains("open") && !$("aboutModal").classList.contains("open")) document.body.classList.remove("lock");
  if (lastFocus && lastFocus.focus) lastFocus.focus();
}

/* ── 静态控件 ── */
$("theme").addEventListener("click", () => {
  theme = theme === "auto" ? "light" : theme === "light" ? "dark" : "auto";
  store.setItem("gal-theme", theme);
  updateThemeBtn();
});
$("lang").addEventListener("click", () => {
  lang = lang === "zh" ? "en" : "zh";
  store.setItem("gal-lang", lang);
  applyI18n();
  render();
});
$("favFilter").addEventListener("click", () => setFavOnly(!favOnly));
$("paletteBtn").addEventListener("click", openPalette);
$("aboutBtn").addEventListener("click", openAbout);
$("aboutBtn2").addEventListener("click", openAbout);
$("aboutClose").addEventListener("click", closeAbout);
$("mclose").addEventListener("click", closeModal);
$("mprev").addEventListener("click", () => stepModal(-1));
$("mnext").addEventListener("click", () => stepModal(1));
$("mDl").addEventListener("click", () => { const it = modalList[modalPos]; if (it) { saveSVG(it); toast(t("toast_dl")); } });
$("mCopy").addEventListener("click", () => {
  const it = modalList[modalPos];
  if (!it) return;
  copyText(it.f).then(ok => toast(ok ? t("toast_copied") : t("toast_copy_fail")));
});
$("mFav").addEventListener("click", () => { const it = modalList[modalPos]; if (it) toggleFav(IDX.get(it)); });
$("zoomIn").addEventListener("click", () => setZoom(lbZoom * 1.25));
$("zoomOut").addEventListener("click", () => setZoom(lbZoom / 1.25));
$("zoomReset").addEventListener("click", resetZoom);
$("aboutCopy").addEventListener("click", () => {
  copyText(PAGES_URL).then(ok => toast(ok ? t("toast_copied") : t("toast_copy_fail")));
});
$("aboutOpen").addEventListener("click", () => window.open(PAGES_URL, "_blank", "noopener"));
$("aboutRepoOpen").addEventListener("click", () => window.open(REPO_URL, "_blank", "noopener"));
$("openRepo").addEventListener("click", () => window.open(REPO_URL, "_blank", "noopener"));
$("browseBtn").addEventListener("click", () => { if ($("main").scrollIntoView) $("main").scrollIntoView({ behavior: "smooth", block: "start" }); });
$("randomBtn").addEventListener("click", randomPick);
$("emptyClear").addEventListener("click", clearFilters);
$("fabClear").addEventListener("click", () => { selectedSet.clear(); render(); });
$("fabDl").addEventListener("click", saveSelected);
$("toTop").addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
$("clearQ").addEventListener("click", () => {
  $("q").value = "";
  window._q = "";
  page = 1;
  syncSearch();
  render();
  $("q").focus();
});
$("sort").addEventListener("change", () => {
  sortKey = $("sort").value;
  store.setItem("gal-sort", sortKey);
  page = 1;
  render();
});
$("density").addEventListener("click", () => {
  density = density === "compact" ? "comfortable" : "compact";
  store.setItem("gal-density", density);
  applyI18n();
  render();
});

["q", "cat", "ser", "fmt"].forEach(id => {
  const el = $(id);
  el.addEventListener("input", () => {
    window["_" + id] = el.value;
    page = 1;
    if (id === "q") syncSearch();
    render();
  });
  el.addEventListener("change", () => {
    if (id !== "q") {
      window["_" + id] = el.value;
      page = 1;
      applyI18n();
      render();
    }
  });
});

/* ── 动态控件 ── */
document.addEventListener("click", e => {
  const tgt = e.target;
  if (!tgt || !tgt.closest) return;
  const dl = tgt.closest("[data-dl]");
  if (dl) { e.stopPropagation(); saveSVG(DATA[+dl.dataset.dl]); toast(t("toast_dl")); return; }
  const fav = tgt.closest("[data-fav]");
  if (fav) { e.stopPropagation(); toggleFav(+fav.dataset.fav); return; }
  const sel = tgt.closest("[data-sel]");
  if (sel) { e.stopPropagation(); toggleSel(+sel.dataset.sel); return; }
  const rel = tgt.closest("[data-rel]");
  if (rel) { openRelated(+rel.dataset.rel); return; }
  const pal = tgt.closest("[data-pal]");
  if (pal) { runPalette(+pal.dataset.pal); return; }
  const pg = tgt.closest("[data-pg]");
  if (pg && !pg.disabled) { page = +pg.dataset.pg; render(); window.scrollTo(0, 0); return; }
  const chip = tgt.closest("[data-chip]");
  if (chip) { selectCat(chip.dataset.chip); return; }
  const rm = tgt.closest("[data-rm]");
  if (rm) { removeFilter(rm.dataset.rm); return; }
  const card = tgt.closest(".card");
  if (card) { openModal(+card.dataset.i); return; }
});

$("modal").addEventListener("click", e => { if (e.target.id === "modal") closeModal(); });
$("aboutModal").addEventListener("click", e => { if (e.target.id === "aboutModal") closeAbout(); });
$("palette").addEventListener("click", e => { if (e.target.id === "palette") closePalette(); });

$("palQ").addEventListener("input", () => renderPalette($("palQ").value));
$("palQ").addEventListener("keydown", e => {
  if (e.key === "ArrowDown") { e.preventDefault(); movePal(1); }
  else if (e.key === "ArrowUp") { e.preventDefault(); movePal(-1); }
  else if (e.key === "Enter") { e.preventDefault(); runPalette(palSel); }
});

/* ── 灯箱缩放/平移 ── */
const stage = $("lbStage");
stage.addEventListener("wheel", e => {
  if (!$("modal").classList.contains("open")) return;
  e.preventDefault();
  setZoom(lbZoom * (e.deltaY < 0 ? 1.12 : 0.89));
}, { passive: false });
stage.addEventListener("dblclick", e => { if (e.target.id === "mimg") setZoom(lbZoom > 1 ? 1 : 2); });
stage.addEventListener("pointerdown", e => {
  if (lbZoom <= 1 || e.button !== 0) return;
  lbDrag = { x: e.clientX - lbX, y: e.clientY - lbY };
  stage.classList.add("grabbing");
});
window.addEventListener("pointermove", e => {
  if (!lbDrag) return;
  lbX = e.clientX - lbDrag.x;
  lbY = e.clientY - lbDrag.y;
  applyZoom();
});
window.addEventListener("pointerup", () => { lbDrag = null; stage.classList.remove("grabbing"); });

/* ── 键盘 ── */
function isTyping(el) {
  if (!el || !el.tagName) return false;
  const tag = el.tagName;
  return tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || el.isContentEditable;
}
document.addEventListener("keydown", e => {
  const modalOpen = $("modal").classList.contains("open");
  const aboutOpen = $("aboutModal").classList.contains("open");
  const palOpen = $("palette").classList.contains("open");
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
    e.preventDefault();
    if (palOpen) closePalette(); else openPalette();
    return;
  }
  if (e.key === "Escape") {
    if (palOpen) { closePalette(); return; }
    if (aboutOpen) { closeAbout(); return; }
    if (modalOpen) { closeModal(); return; }
    if (selectedSet.size) { selectedSet.clear(); render(); }
    return;
  }
  if (palOpen) return;
  if (modalOpen) {
    if (e.key === "ArrowLeft") { e.preventDefault(); stepModal(-1); }
    else if (e.key === "ArrowRight") { e.preventDefault(); stepModal(1); }
    else if (e.key === "+" || e.key === "=") { e.preventDefault(); setZoom(lbZoom * 1.18); }
    else if (e.key === "-") { e.preventDefault(); setZoom(lbZoom / 1.18); }
    else if (e.key === "0") { e.preventDefault(); resetZoom(); }
    else if (e.key === "d" || e.key === "D") { saveSVG(modalList[modalPos]); toast(t("toast_dl")); }
    else if (e.key === "f" || e.key === "F") { const it = modalList[modalPos]; if (it) toggleFav(IDX.get(it)); }
    return;
  }
  if (aboutOpen) return;
  if (isTyping(e.target)) return;
  if (e.key === "/") { e.preventDefault(); $("q").focus(); }
  else if (e.key === "r" || e.key === "R") { randomPick(); }
  else if (e.key === "f" || e.key === "F") { setFavOnly(!favOnly); }
  else if (e.key === "?") { e.preventDefault(); openAbout(); }
});

/* ── 图片渐显 / 回顶 ── */
$("grid").addEventListener("load", e => { if (e.target && e.target.tagName === "IMG") e.target.classList.add("loaded"); }, true);
$("grid").addEventListener("error", e => { if (e.target && e.target.tagName === "IMG") e.target.classList.add("loaded"); }, true);
const raf = window.requestAnimationFrame || (fn => setTimeout(fn, 16));
let scrollTick = false;
window.addEventListener("scroll", () => {
  if (scrollTick) return;
  scrollTick = true;
  raf(() => { $("toTop").classList.toggle("show", window.scrollY > 700); scrollTick = false; });
}, { passive: true });

buildHeroArt();
applyI18n();
syncSearch();
render();
"""


def render_html():
    """按当前 manifest 渲染 index.html，返回 (html, 素材数)。"""
    items = collect()
    n_main = sum(1 for p in (ROOT / "assets").glob("*/*/*.svg")
                 if not p.name.endswith(".en.svg"))
    if len(items) != n_main:
        raise SystemExit(f"manifest 条目 {len(items)} 与磁盘主素材 {n_main} 不一致，先补齐 manifest")
    data = json.dumps(items, ensure_ascii=False, separators=(",", ":"))
    i18n = json.dumps(I18N, ensure_ascii=False)
    cats_js = json.dumps([{"id": f"{n}-{d}", "zh": z, "en": e} for n, d, z, e in CATS],
                         ensure_ascii=False)
    series_js = json.dumps({"zh": SERIES_ZH, "en": SERIES_EN}, ensure_ascii=False)

    html = (
        HTML_TOP + HTML_BOTTOM +
        "<script>\n"
        "const DATA=__DATA__, I18N=__I18N__, CATS=__CATS__, SERIES=__SERIES__, PAGE=__PAGE__;\n"
        + JS_CORE + "\n" + JS_UI +
        "\n</script>\n</body>\n</html>\n"
    )
    for k, v in {
        "__CSS__": css(), "__DATA__": data, "__I18N__": i18n,
        "__CATS__": cats_js, "__SERIES__": series_js, "__PAGE__": str(PAGE),
    }.items():
        html = html.replace(k, v)
    return html, len(items)


def main(argv=None):
    ap = argparse.ArgumentParser(description="生成或校验根 index.html")
    ap.add_argument("--check", action="store_true", help="只校验 index.html 是否与 manifest 同步")
    args = ap.parse_args(argv)
    html, n = render_html()
    target = ROOT / "index.html"
    if args.check:
        current = target.read_text(encoding="utf-8")
        if current != html:
            print("index.html 与 manifest 不同步，请运行 python3 tools/reorg/build_gallery.py")
            return 1
        print(f"index.html 与 manifest 同步：{n} 素材")
        return 0
    target.write_text(html, encoding="utf-8", newline="\n")
    print(f"index.html 生成：{n} 素材，{len(html)//1024} KB")
    return 0


if __name__ == "__main__":
    main()


