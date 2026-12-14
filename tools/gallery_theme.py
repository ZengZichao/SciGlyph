#!/usr/bin/env python3
"""SciGlyph 画廊的统一设计系统（CSS）。

对外接口（供根 index.html 构建器 tools/reorg/build_gallery.py 内嵌）：
  css()          —— 完整样式表：亮/暗变量（data-theme 手动覆盖 + prefers-color-scheme 跟随）
                    + 12 学科色板 + 布局/卡片/控件/灯箱/命令面板 + 打印 + 响应式。
  LIGHT / DARK   —— 两态变量字典（:root[data-theme=…] 生成用）。

四态组合 = {zh,en} × {light,dark}：语言只影响 UI 文案（JS data-i18n），主题由 CSS 变量切换；
本文件保证两主题的对比度（正文 ≥ 7:1，次要文字 ≥ 4.5:1）。
"""
from __future__ import annotations

LIGHT = {
    "--bg": "#F4F6F8",
    "--bg-deep": "#E8ECF0",
    "--surface": "#FFFFFF",
    "--surface-2": "#F8FAFB",
    "--ink": "#14181D",
    "--ink-2": "#49525C",
    "--ink-3": "#5F6B77",
    "--line": "#DFE4E9",
    "--line-strong": "#C5CDD5",
    "--accent": "#0B6B5E",
    "--accent-2": "#2563EB",
    "--accent-soft": "#E2F0ED",
    "--accent-ink": "#FFFFFF",
    "--accent-ring": "rgba(11,107,94,.18)",
    "--chip": "#EDF1F5",
    "--thumb-bg": "#F9FBFC",
    "--scrim": "rgba(10,14,18,.70)",
    "--bar-bg": "rgba(248,250,252,.86)",
    "--shadow-1": "0 1px 2px rgba(15,23,32,.06)",
    "--shadow-2": "0 22px 48px -22px rgba(15,23,32,.30)",
    "--fab-bg": "#14181D",
    "--fab-fg": "#F5F7F9",
    "--dot": "rgba(15,23,32,.10)",
    "--gold": "#A16207",
    "--warn": "#B45309",
    "--glow": "radial-gradient(1200px 640px at 82% -12%,rgba(11,107,94,.10),transparent 62%),radial-gradient(900px 520px at -8% 18%,rgba(37,99,235,.07),transparent 58%)",
    "--cat-01": "#0F766E", "--cat-02": "#7C3AED", "--cat-03": "#B45309",
    "--cat-04": "#15803D", "--cat-05": "#0369A1", "--cat-06": "#BE123C",
    "--cat-07": "#0E7490", "--cat-08": "#4F46E5", "--cat-09": "#A16207",
    "--cat-10": "#9333EA", "--cat-11": "#C2410C", "--cat-12": "#475569",
}
DARK = {
    "--bg": "#0A0D11",
    "--bg-deep": "#07090C",
    "--surface": "#131820",
    "--surface-2": "#0F141A",
    "--ink": "#EDF2F6",
    "--ink-2": "#B2BDC8",
    "--ink-3": "#8A96A3",
    "--line": "#232B35",
    "--line-strong": "#37414D",
    "--accent": "#5AD6BA",
    "--accent-2": "#7CB8FF",
    "--accent-soft": "#102E2A",
    "--accent-ink": "#06110F",
    "--accent-ring": "rgba(90,214,186,.26)",
    "--chip": "#202832",
    "--thumb-bg": "#EDF0F3",
    "--scrim": "rgba(3,5,8,.78)",
    "--bar-bg": "rgba(10,13,17,.86)",
    "--shadow-1": "0 1px 2px rgba(0,0,0,.5)",
    "--shadow-2": "0 24px 60px -24px rgba(0,0,0,.75)",
    "--fab-bg": "#EDF2F6",
    "--fab-fg": "#0A0D11",
    "--dot": "rgba(15,23,32,.15)",
    "--gold": "#F2C14E",
    "--warn": "#F2C14E",
    "--glow": "radial-gradient(1200px 640px at 82% -12%,rgba(90,214,186,.12),transparent 62%),radial-gradient(900px 520px at -8% 18%,rgba(124,184,255,.08),transparent 58%)",
    "--cat-01": "#5EEAD4", "--cat-02": "#C4B5FD", "--cat-03": "#FBBF24",
    "--cat-04": "#86EFAC", "--cat-05": "#7DD3FC", "--cat-06": "#FDA4AF",
    "--cat-07": "#67E8F9", "--cat-08": "#A5B4FC", "--cat-09": "#FDE047",
    "--cat-10": "#D8B4FE", "--cat-11": "#FDBA74", "--cat-12": "#CBD5E1",
}


def _vars(d: dict, selector: str) -> str:
    body = ";".join(f"{k}:{v}" for k, v in d.items())
    return f"{selector}{{{body}}}"


def css() -> str:
    light = _vars(LIGHT, ":root,:root[data-theme=light]")
    dark_manual = _vars(DARK, ':root[data-theme=dark]')
    dark_auto = _vars(DARK, ':root[data-theme="auto"]')

    tokens = """
:root{
  --topbar-h:64px;
  --maxw:1360px;
  --radius-lg:22px;
  --radius:14px;
  --radius-sm:9px;
  --font-sans:"SF Pro Text","PingFang SC","Microsoft YaHei","Noto Sans CJK SC","Segoe UI",system-ui,-apple-system,sans-serif;
  --font-display:"SF Pro Display","PingFang SC","Noto Sans CJK SC","Segoe UI",system-ui,-apple-system,sans-serif;
  --font-mono:"SF Mono","JetBrains Mono","Cascadia Code",ui-monospace,Menlo,Consolas,monospace;
}
[data-cat="01"]{--cat:var(--cat-01)}[data-cat="02"]{--cat:var(--cat-02)}
[data-cat="03"]{--cat:var(--cat-03)}[data-cat="04"]{--cat:var(--cat-04)}
[data-cat="05"]{--cat:var(--cat-05)}[data-cat="06"]{--cat:var(--cat-06)}
[data-cat="07"]{--cat:var(--cat-07)}[data-cat="08"]{--cat:var(--cat-08)}
[data-cat="09"]{--cat:var(--cat-09)}[data-cat="10"]{--cat:var(--cat-10)}
[data-cat="11"]{--cat:var(--cat-11)}[data-cat="12"]{--cat:var(--cat-12)}
"""

    print_block = (
        "@media print{"
        ".topbar,.hero,.filterbar,.result-tools,.active-filters,.pager,.modal,.footer,"
        ".fab-bar,.toast,.to-top,.palette,.skip{display:none!important}"
        "body{background:#fff;color:#000}"
        "body.lock{overflow:visible}"
        ".main-area{max-width:none;padding:0}"
        ".resultbar{margin:0 0 6mm}"
        ".grid{grid-template-columns:repeat(5,1fr)!important;gap:6mm}"
        ".card{border:1px solid #bbb;break-inside:avoid;box-shadow:none!important;background:#fff;border-radius:0;padding:6px}"
        ".thumb{background:#fff;border:none;border-radius:0}"
        ".card-actions,.card-idx,.badge,.sub{display:none!important}"
        ".name{color:#000}"
        "}"
    )

    layout = """
*,*::before,*::after{box-sizing:border-box}
html{font-size:16px;-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:150px}
body{margin:0;background:var(--bg);background-image:var(--glow,none);background-attachment:fixed;
  color:var(--ink);font-family:var(--font-sans);font-weight:400;line-height:1.55;
  letter-spacing:-0.011em;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;
  transition:background-color .25s ease,color .25s ease}
body.lock{overflow:hidden}
img{max-width:100%}
button,input,select{font:inherit;color:inherit}
button{cursor:pointer}
h1,h2,h3,h4,p,figure,dl,dd{margin:0}
a{color:inherit}
::selection{background:var(--accent);color:var(--accent-ink)}
:where(button,a,input,select,[tabindex]):focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.skip{position:fixed;left:12px;top:-60px;z-index:2000;background:var(--ink);color:var(--bg);
  padding:10px 16px;border-radius:10px;text-decoration:none;transition:top .2s}
.skip:focus{top:12px}

/* ─── Top bar ───────────────────────────────────────────── */
.topbar{position:sticky;top:0;z-index:100;height:var(--topbar-h);
  background:var(--bar-bg);border-bottom:1px solid var(--line);
  backdrop-filter:blur(20px) saturate(160%);-webkit-backdrop-filter:blur(20px) saturate(160%)}
.topbar-inner{max-width:var(--maxw);margin:0 auto;height:100%;padding:0 28px;
  display:flex;align-items:center;gap:22px}
.brand{display:flex;align-items:center;gap:11px;text-decoration:none;min-width:0}
.brand-mark{width:32px;height:32px;flex:none;border-radius:9px;background:var(--ink);color:var(--bg);
  display:grid;place-items:center;box-shadow:var(--shadow-1)}
.brand-mark svg{width:19px;height:19px}
.brand-name{font-family:var(--font-display);font-size:19px;font-weight:750;letter-spacing:-.025em;white-space:nowrap}
.brand-sub{font-size:11.5px;color:var(--ink-3);padding-left:13px;margin-left:2px;
  border-left:1px solid var(--line);white-space:nowrap;letter-spacing:.01em}
.top-actions{margin-left:auto;display:flex;align-items:center;gap:5px;min-width:0}
.btn{display:inline-flex;align-items:center;gap:7px;height:36px;padding:0 12px;
  border:1px solid transparent;border-radius:10px;background:transparent;color:var(--ink-2);
  font-size:12.5px;font-weight:500;white-space:nowrap;text-decoration:none;
  transition:background .16s,color .16s,border-color .16s,transform .1s}
.btn:hover{background:var(--surface);border-color:var(--line);color:var(--ink)}
.btn:active{transform:scale(.96)}
.btn svg{width:15px;height:15px;flex:none}
.btn .pill{font-family:var(--font-mono);font-size:10px;line-height:1;padding:3px 5px;border-radius:999px;
  background:var(--chip);color:var(--ink-2)}
.btn[aria-pressed=true]{background:var(--accent-soft);color:var(--accent);border-color:transparent}
.search-trigger{height:36px;padding:0 8px 0 12px;gap:8px;border:1px solid var(--line);
  border-radius:10px;background:var(--surface-2);color:var(--ink-3);font-size:12.5px;min-width:180px}
.search-trigger:hover{color:var(--ink);border-color:var(--line-strong);background:var(--surface)}
.search-trigger svg{width:15px;height:15px;flex:none}
.search-trigger .st-label{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.search-trigger .kbd{margin-left:auto}
.kbd{font-family:var(--font-mono);font-size:10px;line-height:1;padding:4px 6px;border-radius:5px;
  border:1px solid var(--line);border-bottom-width:2px;background:var(--bg);color:var(--ink-3)}
.icon-btn{width:36px;height:36px;padding:0;justify-content:center}
.theme-icons{display:grid;place-items:center;width:15px;height:15px}
.theme-icons svg{grid-area:1/1;display:none;width:15px;height:15px}
#theme[data-mode=auto] .i-auto,#theme[data-mode=light] .i-light,#theme[data-mode=dark] .i-dark{display:block}
.btn-label{display:inline}

/* ─── Hero ──────────────────────────────────────────────── */
.hero{position:relative;padding:62px 0 46px;overflow:hidden}
.hero-inner{max-width:var(--maxw);margin:0 auto;padding:0 28px;
  display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.02fr);gap:54px;align-items:center}
.eyebrow{display:inline-flex;align-items:center;gap:9px;font-size:11px;font-weight:650;
  letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3)}
.eyebrow::before{content:"";width:20px;height:1px;background:var(--accent)}
.hero h1{font-family:var(--font-display);font-size:clamp(40px,5.1vw,66px);line-height:1.03;
  letter-spacing:-.038em;font-weight:750;margin:16px 0 0;text-wrap:balance}
.hero h1 .grad{display:block;background:linear-gradient(104deg,var(--accent) 0%,var(--accent-2) 92%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  -webkit-text-fill-color:transparent;padding-bottom:.06em}
.lede{font-size:16.5px;line-height:1.68;color:var(--ink-2);max-width:560px;margin-top:22px}
.hero-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:28px}
.action{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 20px;border-radius:12px;
  border:1px solid var(--line);background:var(--surface);color:var(--ink);font-size:13.5px;
  font-weight:600;text-decoration:none;transition:transform .15s,box-shadow .2s,border-color .2s}
.action:hover{border-color:var(--line-strong);box-shadow:var(--shadow-2);transform:translateY(-1px)}
.action:active{transform:scale(.98)}
.action.primary{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.action.primary:hover{box-shadow:0 16px 34px -16px var(--accent)}
.action svg{width:15px;height:15px}
.hero-stats{display:flex;margin-top:38px;padding-top:22px;border-top:1px solid var(--line)}
.hero-stats div{padding-right:26px;margin-right:26px;border-right:1px solid var(--line)}
.hero-stats div:last-child{border-right:0;margin-right:0;padding-right:0}
.hero-stats strong{display:block;font-family:var(--font-display);font-size:23px;font-weight:750;
  letter-spacing:-.025em;line-height:1.15}
.hero-stats span{display:block;margin-top:3px;font-size:10.5px;letter-spacing:.08em;
  text-transform:uppercase;color:var(--ink-3)}
.hero-note{display:flex;gap:7px;align-items:flex-start;margin-top:18px;font-size:11.5px;
  line-height:1.55;color:var(--ink-3);max-width:540px}
.hero-note::before{content:"⚠";color:var(--warn);flex:none;line-height:1.35}
.hero-art{display:flex;flex-direction:column;gap:14px;overflow:hidden;
  mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);
  -webkit-mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent)}
.art-row{display:flex;gap:14px;width:max-content;animation:marquee 52s linear infinite}
.art-row.b{animation-duration:64s;animation-direction:reverse}
.art-row.c{animation-duration:58s}
.hero-art:hover .art-row{animation-play-state:paused}
.art-tile{width:138px;height:106px;flex:none;border-radius:13px;border:1px solid var(--line);
  background:var(--thumb-bg);box-shadow:var(--shadow-1);
  display:flex;align-items:center;justify-content:center;padding:13px}
.art-tile img{width:100%;height:100%;object-fit:contain;display:block}
@keyframes marquee{from{transform:translateX(0)}to{transform:translateX(-50%)}}

/* ─── Filter bar ────────────────────────────────────────── */
.filterbar{position:sticky;top:var(--topbar-h);z-index:90;
  background:var(--bar-bg);border-bottom:1px solid var(--line);
  backdrop-filter:blur(20px) saturate(160%);-webkit-backdrop-filter:blur(20px) saturate(160%);
  box-shadow:0 10px 28px -26px rgba(0,0,0,.55)}
.filter-inner{max-width:var(--maxw);margin:0 auto;padding:12px 28px 6px;
  display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.search-field{position:relative;flex:1 1 280px;min-width:190px;display:flex;align-items:center}
.search-field>svg{position:absolute;left:14px;width:16px;height:16px;color:var(--ink-3);pointer-events:none}
#q{width:100%;height:44px;padding:0 96px 0 40px;border:1px solid var(--line);border-radius:12px;
  background:var(--surface);color:var(--ink);font-size:14px;letter-spacing:-.01em;
  transition:border-color .16s,box-shadow .16s,background .16s}
#q::placeholder{color:var(--ink-3)}
#q:hover{border-color:var(--line-strong)}
#q:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-ring)}
.search-kbd{position:absolute;right:11px;pointer-events:none}
.search-clear{position:absolute;right:44px;width:26px;height:26px;border:0;border-radius:7px;
  background:var(--chip);color:var(--ink-2);display:none;place-items:center;padding:0}
.search-clear svg{width:12px;height:12px}
.search-field.has-value .search-clear{display:grid}
.search-field.has-value .search-kbd{display:none}
.select{position:relative;display:flex;align-items:center}
.select select{appearance:none;-webkit-appearance:none;height:44px;padding:0 34px 0 14px;
  border:1px solid var(--line);border-radius:12px;background:var(--surface);color:var(--ink);
  font-size:13px;cursor:pointer;max-width:190px;transition:border-color .16s,box-shadow .16s}
.select select:hover{border-color:var(--line-strong)}
.select select:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-ring)}
.select::after{content:"";position:absolute;right:14px;top:50%;width:6px;height:6px;
  border-right:1.6px solid var(--ink-3);border-bottom:1.6px solid var(--ink-3);
  transform:translateY(-70%) rotate(45deg);pointer-events:none}
.tool-btn{display:inline-flex;align-items:center;gap:7px;height:44px;padding:0 14px;
  border:1px solid var(--line);border-radius:12px;background:var(--surface);color:var(--ink-2);
  font-size:12.5px;font-weight:500;white-space:nowrap;transition:border-color .16s,color .16s,background .16s}
.tool-btn:hover{border-color:var(--line-strong);color:var(--ink)}
.tool-btn[aria-pressed=true]{background:var(--accent-soft);border-color:transparent;color:var(--accent)}
.tool-btn svg{width:15px;height:15px}
.chiprow{max-width:var(--maxw);margin:0 auto;padding:4px 28px 11px;
  display:flex;gap:8px;overflow-x:auto;scrollbar-width:none}
.chiprow::-webkit-scrollbar{display:none}
.chip{display:inline-flex;align-items:center;gap:7px;height:32px;padding:0 11px;flex:none;
  border:1px solid var(--line);border-radius:999px;background:var(--surface);color:var(--ink-2);
  font-size:12px;font-weight:500;white-space:nowrap;transition:background .16s,color .16s,border-color .16s}
.chip:hover{border-color:var(--line-strong);color:var(--ink)}
.chip .dot{width:7px;height:7px;border-radius:50%;background:var(--cat,var(--accent));flex:none}
.chip .n{font-family:var(--font-mono);font-size:9.5px;color:var(--ink-3)}
.chip.active{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.chip.active .n{color:var(--bg);opacity:.62}
.chip.active .dot{box-shadow:0 0 0 2px var(--bg)}
.chip[data-chip=""] .dot{background:linear-gradient(135deg,var(--accent),var(--accent-2))}

/* ─── Results / grid ────────────────────────────────────── */
.main-area{max-width:var(--maxw);margin:0 auto;padding:26px 28px 60px}
.resultbar{display:flex;align-items:flex-end;gap:14px;flex-wrap:wrap;margin-bottom:16px}
.result-count{display:flex;align-items:baseline;gap:9px;min-width:0}
#count{font-family:var(--font-display);font-size:32px;font-weight:750;line-height:1;
  letter-spacing:-.035em;font-variant-numeric:tabular-nums}
.result-unit{font-size:12.5px;color:var(--ink-3);white-space:nowrap}
.result-tools{margin-left:auto;display:flex;gap:7px;align-items:center;flex-wrap:wrap}
.mini-select{position:relative;display:flex;align-items:center}
.mini-select select{appearance:none;-webkit-appearance:none;height:36px;padding:0 30px 0 12px;
  border:1px solid var(--line);border-radius:9px;background:var(--surface);color:var(--ink-2);
  font-size:12px;cursor:pointer}
.mini-select::after{content:"";position:absolute;right:12px;top:50%;width:5px;height:5px;
  border-right:1.5px solid var(--ink-3);border-bottom:1.5px solid var(--ink-3);
  transform:translateY(-70%) rotate(45deg);pointer-events:none}
.mini-btn{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 11px;
  border:1px solid var(--line);border-radius:9px;background:var(--surface);color:var(--ink-2);
  font-size:12px;font-weight:500}
.mini-btn:hover{border-color:var(--line-strong);color:var(--ink)}
.mini-btn svg{width:14px;height:14px}
.mini-btn[aria-pressed=true]{background:var(--accent-soft);border-color:transparent;color:var(--accent)}
.active-filters{display:flex;align-items:center;gap:7px;flex-wrap:wrap;margin:0 0 16px}
.active-filters[hidden]{display:none}
.af-label{font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-3)}
.af-chip{display:inline-flex;align-items:center;gap:6px;height:26px;padding:0 9px;
  border-radius:999px;background:var(--chip);color:var(--ink-2);font-size:11.5px}
.af-chip button{width:16px;height:16px;border:0;border-radius:50%;background:transparent;
  color:var(--ink-3);display:grid;place-items:center;padding:0;font-size:12px;line-height:1}
.af-chip button:hover{background:var(--line);color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(236px,1fr));gap:16px}
.grid.compact{grid-template-columns:repeat(auto-fill,minmax(172px,1fr));gap:11px}
.card{position:relative;background:var(--surface);border:1px solid var(--line);
  border-radius:16px;padding:9px;margin:0;cursor:zoom-in;
  display:flex;flex-direction:column;gap:9px;min-width:0;
  transition:transform .22s cubic-bezier(.2,.7,.3,1),box-shadow .22s,border-color .22s}
.card::before{content:"";position:absolute;left:16px;right:16px;top:0;height:2px;border-radius:2px;
  background:var(--cat,var(--accent));opacity:0;transition:opacity .22s}
.card:hover{transform:translateY(-4px);border-color:var(--line-strong);box-shadow:var(--shadow-2)}
.card:hover::before{opacity:1}
.card:active{transform:translateY(-1px) scale(.995)}
.card.selected{border-color:var(--accent);box-shadow:0 0 0 2px var(--accent-ring),var(--shadow-1)}
.thumb{position:relative;background:var(--thumb-bg);border-radius:10px;aspect-ratio:4/3;
  width:100%;display:flex;align-items:center;justify-content:center;overflow:hidden}
.thumb img{width:86%;height:86%;object-fit:contain;display:block;opacity:0;
  transition:opacity .35s ease,transform .32s cubic-bezier(.2,.7,.3,1)}
.thumb img.loaded{opacity:1}
.card:hover .thumb img{transform:scale(1.045)}
.card-idx{position:absolute;left:9px;top:9px;z-index:1;font-family:var(--font-mono);font-size:9px;
  letter-spacing:.02em;color:#59616C;background:rgba(255,255,255,.82);padding:2px 6px;
  border-radius:5px;opacity:.85}
.card-actions{position:absolute;right:8px;top:8px;z-index:2;display:flex;gap:5px;
  opacity:0;transform:translateY(-3px);transition:opacity .16s,transform .16s}
.card:hover .card-actions,.card:focus-within .card-actions{opacity:1;transform:none}
.mini{width:29px;height:29px;padding:0;border:1px solid rgba(15,20,25,.10);border-radius:9px;
  background:rgba(255,255,255,.94);color:#20262E;display:grid;place-items:center;
  backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);
  transition:background .15s,transform .1s,color .15s}
.mini:hover{background:#fff;transform:translateY(-1px)}
.mini:active{transform:scale(.92)}
.mini svg{width:14px;height:14px}
.mini.is-on{background:var(--gold,#A16207);border-color:transparent;color:#fff}
.mini[data-fav].is-on{background:#A16207;color:#fff}
.mini[data-sel].is-on{background:var(--accent);color:var(--accent-ink)}
.mini[data-sel].is-on svg{display:none}
.mini[data-sel].is-on::after{content:"";width:5px;height:9px;
  border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}
.card-body{display:flex;flex-direction:column;gap:4px;padding:0 3px 2px;min-width:0}
.card .name{font-size:13.5px;font-weight:620;line-height:1.35;color:var(--ink);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card .sub{display:flex;align-items:center;gap:6px;font-size:10.5px;color:var(--ink-3);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card .sub .dot{width:6px;height:6px;border-radius:50%;background:var(--cat,var(--accent));flex:none}
.grid.compact .card{padding:7px;border-radius:13px;gap:7px}
.grid.compact .card .name{font-size:12px}
.grid.compact .card .sub{font-size:9.5px}
.grid.compact .card-idx{display:none}
.grid.compact .thumb{border-radius:8px}

/* ─── Empty / pager ─────────────────────────────────────── */
.empty{padding:72px 24px;text-align:center;color:var(--ink-3)}
.empty .e-icon{width:52px;height:52px;margin:0 auto 16px;border-radius:16px;
  background:var(--surface);border:1px solid var(--line);display:grid;place-items:center;color:var(--ink-3)}
.empty .e-icon svg{width:24px;height:24px}
.empty h3{font-family:var(--font-display);font-size:19px;font-weight:650;color:var(--ink);margin-bottom:6px}
.empty p{font-size:13.5px;margin-bottom:18px}
.pager{display:flex;justify-content:center;align-items:center;gap:6px;margin:40px 0 0;flex-wrap:wrap}
.pager button{min-width:38px;height:38px;padding:0 10px;border:1px solid var(--line);
  border-radius:10px;background:var(--surface);color:var(--ink-2);
  font-family:var(--font-mono);font-size:12px;transition:border-color .16s,color .16s,background .16s}
.pager button:hover:not(:disabled){border-color:var(--accent);color:var(--ink)}
.pager button[aria-current=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.pager button:disabled{opacity:.32;cursor:default}
.pager .gap{color:var(--ink-3);padding:0 3px;font-family:var(--font-mono);font-size:12px}
.pager .pageinfo{margin-left:8px;font-family:var(--font-mono);font-size:11px;color:var(--ink-3)}

/* ─── Footer ────────────────────────────────────────────── */
.footer{border-top:1px solid var(--line);background:var(--surface-2);padding:38px 28px 30px}
.footer-inner{max-width:var(--maxw);margin:0 auto;display:flex;gap:28px;flex-wrap:wrap;
  justify-content:space-between;align-items:flex-start}
.footer-brand{display:flex;align-items:center;gap:10px;font-family:var(--font-display);
  font-size:15px;font-weight:700;letter-spacing:-.02em}
.footer-note{font-size:11.5px;color:var(--ink-3);line-height:1.7;max-width:420px}
.footer-links{display:flex;gap:8px;flex-wrap:wrap}
.footer-links .btn{height:32px;font-size:11.5px;border-color:var(--line);background:var(--surface)}
.footer-legal{margin-top:18px;padding-top:16px;border-top:1px solid var(--line);
  font-size:10.5px;color:var(--ink-3);display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.footer-legal .sep{opacity:.45}

/* ─── Lightbox ──────────────────────────────────────────── */
.modal{position:fixed;inset:0;z-index:1000;display:none;align-items:center;justify-content:center;
  padding:22px;background:var(--scrim);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px)}
.modal.open{display:flex;animation:fadeIn .2s ease}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
.modal .close{width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.22);
  background:rgba(255,255,255,.12);color:#fff;font-size:20px;line-height:1;
  display:grid;place-items:center;transition:background .15s,transform .1s}
.modal .close:hover{background:rgba(255,255,255,.22)}
.modal .close:active{transform:scale(.92)}
.lb-shell{position:relative;width:min(1220px,95vw);height:min(760px,88vh);
  background:var(--surface);border:1px solid var(--line);border-radius:var(--radius-lg);
  display:grid;grid-template-columns:minmax(0,1fr) 348px;overflow:hidden;
  box-shadow:0 44px 110px -30px rgba(0,0,0,.65);animation:pop .24s cubic-bezier(.2,.8,.3,1)}
@keyframes pop{from{opacity:0;transform:scale(.975)}to{opacity:1;transform:none}}
.lb-shell>.close{position:absolute;right:14px;top:14px;z-index:5;
  background:var(--surface);border-color:var(--line);color:var(--ink)}
.lb-shell>.close:hover{background:var(--chip)}
.lb-stage{position:relative;display:flex;align-items:center;justify-content:center;overflow:hidden;
  background-color:var(--thumb-bg);background-image:radial-gradient(var(--dot) 1px,transparent 1px);
  background-size:18px 18px;touch-action:none}
.lb-stage img{width:88%;height:82%;object-fit:contain;display:block;transform-origin:center;
  transition:transform .16s ease-out;user-select:none;-webkit-user-drag:none;cursor:zoom-in}
.lb-stage.zoomed img{cursor:grab}
.lb-stage.grabbing img{cursor:grabbing;transition:none}
.lb-nav{position:absolute;top:50%;transform:translateY(-50%);z-index:4;width:42px;height:42px;
  border-radius:50%;border:1px solid rgba(20,25,30,.10);background:rgba(255,255,255,.88);
  color:#20262E;display:grid;place-items:center;backdrop-filter:blur(8px);
  transition:background .15s,transform .1s}
.lb-nav:hover{background:#fff}
.lb-nav:active{transform:translateY(-50%) scale(.94)}
.lb-nav svg{width:16px;height:16px}
.lb-nav.prev{left:14px}
.lb-nav.next{right:14px}
.zoomctl{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);z-index:4;
  display:flex;align-items:center;gap:2px;padding:4px;border-radius:999px;
  border:1px solid rgba(20,25,30,.10);background:rgba(255,255,255,.9);
  backdrop-filter:blur(8px);box-shadow:0 8px 22px -12px rgba(0,0,0,.4)}
.zoomctl button{width:30px;height:30px;border:0;border-radius:50%;background:transparent;
  color:#36404B;display:grid;place-items:center;padding:0}
.zoomctl button:hover{background:rgba(20,25,30,.08)}
.zoomctl button svg{width:14px;height:14px}
.zoomctl .zv{min-width:44px;text-align:center;font-family:var(--font-mono);font-size:10.5px;color:#4A5561}
.lb-info{background:var(--surface);border-left:1px solid var(--line);padding:26px 24px 22px;
  overflow-y:auto;display:flex;flex-direction:column;gap:14px}
.lb-kicker{display:flex;align-items:center;gap:8px;font-size:10px;font-weight:650;
  letter-spacing:.12em;text-transform:uppercase;color:var(--ink-3);padding-right:34px}
.lb-kicker .dot{width:8px;height:8px;border-radius:50%;background:var(--cat,var(--accent));flex:none}
.lb-title{font-family:var(--font-display);font-size:24px;font-weight:700;line-height:1.2;
  letter-spacing:-.025em;color:var(--ink)}
.lb-en{font-size:13.5px;line-height:1.5;color:var(--ink-2);margin-top:-6px}
.lb-meta{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 14px;
  padding:15px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);font-size:12px}
.lb-meta dt{color:var(--ink-3);white-space:nowrap}
.lb-meta dd{color:var(--ink-2);overflow-wrap:anywhere}
.lb-meta dd b{font-weight:600;color:var(--ink)}
.lb-tags{display:flex;flex-wrap:wrap;gap:5px}
.tag{font-size:10.5px;padding:3px 8px;border-radius:999px;background:var(--chip);color:var(--ink-2)}
.lb-rel-title{font-size:9.5px;font-weight:650;letter-spacing:.12em;text-transform:uppercase;
  color:var(--ink-3);margin-top:2px}
.lb-related{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}
.lb-related[hidden],.lb-rel-title[hidden]{display:none}
.rel{display:flex;flex-direction:column;gap:5px;min-width:0;padding:6px;border:1px solid var(--line);
  border-radius:10px;background:var(--thumb-bg);transition:border-color .16s,transform .12s}
.rel:hover{border-color:var(--accent)}
.rel:active{transform:scale(.97)}
.rel img{width:100%;height:52px;object-fit:contain;display:block}
.rel span{font-size:9.5px;line-height:1.3;color:var(--ink-2);text-align:left;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lb-actions{margin-top:auto;display:flex;flex-wrap:wrap;gap:7px}
.lb-actions .action{height:38px;padding:0 13px;font-size:12px;border-radius:10px}
.lb-actions .action.primary{background:var(--accent);border-color:var(--accent)}
.lb-actions .icon-only{width:38px;padding:0;justify-content:center}
.lb-actions .icon-only.is-on{background:#A16207;border-color:#A16207;color:#fff}
.lb-path{font-family:var(--font-mono);font-size:10px;line-height:1.6;color:var(--ink-3);
  overflow-wrap:anywhere;padding-top:2px}

/* ─── About ─────────────────────────────────────────────── */
.about-shell{position:relative;width:min(560px,94vw);max-height:90vh;overflow:auto;
  background:var(--surface);border:1px solid var(--line);border-radius:24px;
  padding:38px 34px 28px;box-shadow:0 44px 110px -30px rgba(0,0,0,.65);
  animation:pop .24s cubic-bezier(.2,.8,.3,1)}
.about-shell>.close{position:absolute;right:14px;top:14px;background:var(--surface-2);
  border-color:var(--line);color:var(--ink)}
.about-shell>.close:hover{background:var(--chip)}
.about-logo{width:52px;height:52px;border-radius:15px;margin:0 auto 14px;background:var(--ink);
  color:var(--bg);display:grid;place-items:center;box-shadow:var(--shadow-1)}
.about-logo svg{width:28px;height:28px}
.about-title{font-family:var(--font-display);font-size:27px;font-weight:750;letter-spacing:-.03em;
  text-align:center;color:var(--ink)}
.about-sub{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-3);
  text-align:center;margin-top:4px}
.about-lead{font-size:13.5px;line-height:1.7;color:var(--ink-2);text-align:center;
  margin:18px auto 22px;max-width:430px}
.about-row{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1px solid var(--line);
  border-radius:12px;background:var(--surface-2);margin-bottom:9px}
.about-label{font-size:10px;font-weight:650;letter-spacing:.1em;text-transform:uppercase;
  color:var(--ink-3);width:74px;flex:none}
.about-url{flex:1;min-width:0;font-family:var(--font-mono);font-size:11px;color:var(--ink-2);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.about-row .mini{flex:none}
.about-chips{display:flex;justify-content:center;gap:6px;flex-wrap:wrap;margin:18px 0}
.about-chips span{font-size:10.5px;padding:4px 10px;border-radius:999px;background:var(--chip);
  color:var(--ink-2)}
.about-keys{display:grid;grid-template-columns:1fr 1fr;gap:8px 18px;margin-top:20px;
  padding-top:18px;border-top:1px solid var(--line)}
.about-keys .k{display:flex;align-items:center;gap:8px;font-size:11.5px;color:var(--ink-2)}
.about-keys kbd{font-family:var(--font-mono);font-size:9.5px;line-height:1;padding:4px 6px;
  min-width:22px;text-align:center;border:1px solid var(--line);border-bottom-width:2px;
  border-radius:5px;background:var(--bg);color:var(--ink-3)}
.about-foot{margin-top:18px;text-align:center;font-size:10.5px;color:var(--ink-3)}

/* ─── Command palette ───────────────────────────────────── */
.palette{position:fixed;inset:0;z-index:1100;display:none;justify-content:center;align-items:flex-start;
  padding:11vh 20px 20px;background:var(--scrim);backdrop-filter:blur(10px)}
.palette.open{display:flex;animation:fadeIn .16s ease}
.palette-panel{width:min(620px,94vw);background:var(--surface);border:1px solid var(--line);
  border-radius:18px;overflow:hidden;box-shadow:0 40px 100px -25px rgba(0,0,0,.6);
  animation:pop .2s cubic-bezier(.2,.8,.3,1)}
.palette-search{display:flex;align-items:center;gap:11px;padding:15px 17px;border-bottom:1px solid var(--line)}
.palette-search svg{width:17px;height:17px;color:var(--ink-3);flex:none}
.palette-search input{flex:1;border:0;background:transparent;color:var(--ink);font-size:15px;
  letter-spacing:-.01em;outline:none}
.palette-list{max-height:min(56vh,460px);overflow:auto;padding:7px}
.pal-section{font-size:9.5px;font-weight:650;letter-spacing:.12em;text-transform:uppercase;
  color:var(--ink-3);padding:10px 11px 4px}
.pal-item{display:flex;align-items:center;gap:10px;width:100%;padding:10px 11px;border:0;
  border-radius:9px;background:transparent;color:var(--ink);font-size:13px;text-align:left}
.pal-item:hover,.pal-item.active{background:var(--accent-soft)}
.pal-item .pi-ico{width:26px;height:26px;flex:none;border-radius:7px;background:var(--chip);
  display:grid;place-items:center;color:var(--ink-3)}
.pal-item .pi-ico svg{width:13px;height:13px}
.pal-item .pi-label{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pal-item .pi-hint{font-size:10.5px;color:var(--ink-3);font-family:var(--font-mono)}
.pal-empty{padding:26px 16px;text-align:center;font-size:12.5px;color:var(--ink-3)}

/* ─── FAB / toast / to-top ──────────────────────────────── */
.fab-bar{position:fixed;left:50%;bottom:22px;z-index:980;display:flex;align-items:center;gap:9px;
  padding:8px 8px 8px 18px;border-radius:999px;background:var(--fab-bg);color:var(--fab-fg);
  box-shadow:0 22px 50px -16px rgba(0,0,0,.55);
  transform:translate(-50%,130px);opacity:0;pointer-events:none;
  transition:transform .3s cubic-bezier(.2,.8,.3,1),opacity .25s}
.fab-bar.visible{transform:translate(-50%,0);opacity:1;pointer-events:auto}
.fab-count{font-size:12.5px;font-weight:600;white-space:nowrap}
.fab-btn{display:inline-flex;align-items:center;gap:6px;height:35px;padding:0 14px;
  border:0;border-radius:999px;font-size:12px;font-weight:600;white-space:nowrap}
.fab-btn.ghost{background:transparent;color:var(--fab-fg);opacity:.72}
.fab-btn.ghost:hover{opacity:1}
.fab-btn.primary{background:var(--accent);color:var(--accent-ink)}
.fab-btn svg{width:13px;height:13px}
.toast{position:fixed;left:50%;bottom:84px;z-index:1200;padding:10px 18px;border-radius:999px;
  background:var(--fab-bg);color:var(--fab-fg);font-size:12.5px;font-weight:500;
  box-shadow:0 18px 40px -14px rgba(0,0,0,.55);
  transform:translate(-50%,14px);opacity:0;pointer-events:none;
  transition:transform .22s,opacity .22s;max-width:min(88vw,440px);text-align:center}
.toast.show{transform:translate(-50%,0);opacity:1}
.to-top{position:fixed;right:22px;bottom:22px;z-index:970;width:42px;height:42px;
  border:1px solid var(--line);border-radius:50%;background:var(--surface);color:var(--ink-2);
  display:grid;place-items:center;box-shadow:var(--shadow-2);
  opacity:0;pointer-events:none;transform:translateY(10px);
  transition:opacity .2s,transform .2s,color .15s}
.to-top:hover{color:var(--ink)}
.to-top.show{opacity:1;pointer-events:auto;transform:none}
.to-top svg{width:16px;height:16px}

/* ─── Responsive ────────────────────────────────────────── */
@media (max-width:1120px){
  .hero-inner{gap:36px}
  .art-tile{width:120px;height:94px}
}
@media (max-width:980px){
  .hero{padding:48px 0 40px}
  .hero-inner{grid-template-columns:minmax(0,1fr)}
  .hero-art{display:none}
  .hero h1{font-size:clamp(36px,7vw,54px)}
  .brand-sub{display:none}
}
@media (max-width:760px){
  :root{--topbar-h:56px}
  .topbar-inner{padding:0 16px;gap:10px}
  .btn-label{display:none}
  #lang .btn-label{display:inline}
  #lang{padding:0 7px;gap:5px}
  .search-trigger{min-width:0;width:36px;justify-content:center;padding:0}
  .search-trigger .st-label,.search-trigger .kbd{display:none}
  .filter-inner{padding:10px 16px 4px}
  .filter-inner .search-field{flex:1 1 100%}
  .filter-inner .select{flex:1 1 0;min-width:0}
  .filter-inner .select select{width:100%;max-width:none;padding:0 24px 0 11px;font-size:12px}
  .chiprow{padding:2px 16px 9px}
  .main-area{padding:20px 16px 48px}
  .hero-inner{padding:0 16px}
  .hero-stats div{padding-right:18px;margin-right:18px}
  .hero-stats strong{font-size:20px}
  .resultbar{align-items:center}
  #count{font-size:27px}
  .result-tools{width:100%;margin-left:0}
  .mini-select{flex:1}
  .mini-select select{width:100%}
  .grid{grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:11px}
  .card{padding:7px;border-radius:13px;gap:7px}
  .card .name{font-size:12px}
  .card .sub{font-size:9.5px}
  .lb-shell{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,52%) minmax(0,48%);
    height:min(780px,92vh);border-radius:18px}
  .lb-stage img{max-height:86%}
  .lb-info{border-left:0;border-top:1px solid var(--line);padding:18px 18px 16px;gap:11px}
  .lb-title{font-size:20px}
  .lb-actions{margin-top:4px}
  .lb-path{display:none}
  .lb-related,.lb-rel-title{display:none}
  .about-shell{padding:32px 20px 24px}
  .about-keys{grid-template-columns:1fr}
  .about-label{width:62px}
  .footer{padding:28px 16px 24px}
  .fab-bar{bottom:14px;padding:7px 7px 7px 15px;max-width:calc(100vw - 24px)}
  .toast{bottom:76px}
  .to-top{right:14px;bottom:14px}
}
@media (max-width:430px){
  .hero h1{font-size:34px}
  .lede{font-size:14.5px}
  .hero-stats{flex-wrap:wrap;gap:12px 0}
  .hero-stats div:nth-child(2){border-right:0}
  .grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
  .card-actions{opacity:1;transform:none}
  .card-idx{display:none}
  .top-actions{gap:1px}
  .modal{padding:8px}
  .lb-nav{display:none}
}
@media (hover:none){
  .card-actions{opacity:1;transform:none}
}
@media (max-width:360px){
  .brand-name{display:none}
  .top-actions{gap:0}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;
    transition-duration:.001ms!important;scroll-behavior:auto!important}
  .art-row{animation:none}
}
"""
    return f"{light}\n{dark_manual}\n@media (prefers-color-scheme:dark){{{dark_auto}}}\n{tokens}\n{print_block}\n{layout}"
