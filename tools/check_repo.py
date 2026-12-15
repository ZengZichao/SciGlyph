#!/usr/bin/env python3
"""新结构唯一总闸门：结构 / 命名 / manifest 严格字段 / SVG 安全 / 许可元数据 /
CJK 字体链 / 字号下限 / 标签零重叠 / 安全标志对称 / 画布一致性 / 可访问性元数据 /
调色板白名单 / 图标规范（24×24、currentColor、线宽）/ 双语 desc / 未引用 defs。

用法：
  python3 tools/check_repo.py            # 全部闸门
  python3 tools/check_repo.py --list     # 附带结构统计
退出码：0 全绿；1 有失败项（逐条列出）。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "review"))

from svgtext import has_cjk_text, safe_fromstring, xml_guard  # noqa: E402
import check_symbol_symmetry as symmetry  # noqa: E402
import fix_label_overlap  # noqa: E402
import legibility  # noqa: E402
import scan_structure  # noqa: E402

ASSETS = ROOT / "assets"
NAME_RE = re.compile(r"^\d{3}-[a-z0-9]+(?:-[a-z0-9]+)*\.svg$")
EN_RE = re.compile(r"^\d{3}-[a-z0-9]+(?:-[a-z0-9]+)*\.en\.svg$")
CAT_DIR_RE = re.compile(r"^\d{2}-[a-z0-9-]+$")
CJK_FALLBACKS = ("PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", "Noto Sans SC",
                 "Heiti SC", "SimHei", "WenQuanYi", "Source Han Sans")
COLOR_VAL_RE = re.compile(r"^(#[0-9a-fA-F]{3,8}|none|currentColor)$")
PALETTE_OK = {
    "#0072B2", "#00857A", "#009E73", "#1B2733", "#1F6F8B", "#2B3A42", "#2B7DE9",
    "#2E7D5B", "#2E86AB", "#33414F", "#3F8FBF", "#5A6B7B", "#5B4B8A", "#5B8C3E",
    "#5FA8C7", "#6B7280", "#6C3FA0", "#7A8B93", "#7B6BA5", "#7FB6CE", "#7FC26B",
    "#8B5A2B", "#8C6D3F", "#93A0AC", "#A2305B", "#A79CC8", "#A9743B", "#B57A17",
    "#B7D7E8", "#B9C6CC", "#B9CFA8", "#BFE0FF", "#C0504D", "#C42D2D", "#C6D3E3",
    "#CFE6D4", "#D55E00", "#D6335C", "#D93025", "#DCEEE4", "#E02020", "#E69F00",
    "#E8871E", "#E8B04B", "#E8EDF2", "#F0D8C8", "#F2F9F4", "#F2F9F5", "#F4F1EA",
    "#F5A623", "#F6DADA", "#F7FAF8", "#F7FBF9", "#F97316", "#FFD100", "#FFFFFF",
}
DESC_PLACEHOLDER = {"需", "同物", "文件夹图标", "待补", "TODO"}
DEF_TAGS = ("marker", "pattern", "linearGradient", "radialGradient", "clipPath",
            "filter", "symbol", "mask")
ICON_W_OK = {"0.75", "1", "1.0", "1.5"}
ICON_W_SCALED_OK = {"1.5", "2", "2.0", "3", "3.0"}
REQUIRED_ITEM_FIELDS = ("file", "name_zh", "name_en", "tags", "series", "format",
                        "category", "canvas", "license", "license_uri", "attribution")
SERIES_OK = {"classic", "atlas", "icon24", "primitives", "labflow"}
FORMAT_OK = {"illustration", "diagram", "icon"}
CJK_IN_EN = re.compile(r"[㐀-鿿豈-﫿]")
EDIT_RESIDUE = re.compile(r"同上|变体同步|已同步|请主控|待主控|需人工|作废|二选一|未落盘|待重画|理由[:：]|※|`")


def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def check_structure(fails):
    cats = sorted(d.name for d in ASSETS.iterdir() if d.is_dir())
    expect = sorted(c["id"] for c in load_json(ASSETS / "manifest.json")["categories"])
    if cats != expect:
        fails.append(f"结构: 大类目录 {cats} != manifest 声明 {expect}")
    return cats


def check_naming(fails):
    names = Counter()
    for cat in sorted(ASSETS.iterdir()):
        if not cat.is_dir():
            if cat.name != "manifest.json":
                fails.append(f"结构: assets 下出现非目录 {cat.name}")
            continue
        if not CAT_DIR_RE.match(cat.name):
            fails.append(f"命名: 大类目录名不合规 {cat.name}")
        subdirs = [d for d in cat.iterdir() if d.is_dir()]
        # 映射表为最高依据（如 12-icons-ui 仅 1 个子目录、03 仅 2 个），上限 12
        if not 1 <= len(subdirs) <= 12:
            fails.append(f"结构: {cat.name} 二级目录数 {len(subdirs)} 不在 1~12")
        for sub in subdirs:
            if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", sub.name):
                fails.append(f"命名: 二级目录名不合规 {cat.name}/{sub.name}")
            nums = []
            for f in sub.iterdir():
                if f.is_dir():
                    fails.append(f"结构: 二级目录下出现子目录 {f}")
                    continue
                if f.name == "manifest.json":
                    continue
                if not (NAME_RE.match(f.name) or EN_RE.match(f.name)):
                    fails.append(f"命名: 文件名不合规 {f.relative_to(ASSETS)}")
                    continue
                if re.match(r"^\d{3}-\d{2}-", f.name):
                    fails.append(f"命名: 文件名含双编号前缀 {f.relative_to(ASSETS)}")
                names[f.name] += 1
                m = re.match(r"^(\d{3})-", f.name)
                if m:
                    nums.append(int(m.group(1)))
            if nums:
                want = list(range(1, len(set(nums)) + 1))
                if sorted(set(nums)) != want:
                    fails.append(f"编号: {cat.name}/{sub.name} 序号不连续或重复")
    for n, c in names.items():
        if c > 1:
            fails.append(f"命名: 文件名全库重复 {n}")
    return sum(names.values())


def check_svg_safety(fails):
    """零脚本 / 零外链 / 零位图 / 字面 hex / 许可元数据 / 字体链 / 字号 / 重叠 / zh-en 配对。"""
    n_svg = n_en = 0
    zh_with_text = set()
    en_files = set()
    for p in sorted(ASSETS.rglob("*.svg")):
        rel = str(p.relative_to(ROOT))
        n_svg += 1
        if p.name.endswith(".en.svg"):
            n_en += 1
            en_files.add(str(p.relative_to(ASSETS)))
        raw = p.read_text(encoding="utf-8")
        g = xml_guard(raw)
        if g:
            fails.append(f"SVG 安全 {rel}: {g}")
        low = raw.lower()
        if "<script" in low or "javascript:" in low:
            fails.append(f"SVG 安全 {rel}: 含脚本")
        if "<image" in low or "data:image" in low:
            fails.append(f"SVG 安全 {rel}: 含内嵌位图")
        for m in re.finditer(r'(?:xlink:href|href)="(.*?)"', raw):
            v = m.group(1)
            if v.startswith(("http://", "https://", "//")):
                fails.append(f"SVG 安全 {rel}: 外链 {v[:60]}")
        if "<style" in low or "var(" in low or "calc(" in low:
            fails.append(f"SVG 安全 {rel}: 含 <style>/var()/calc()")
        for mu in re.finditer(r"url\(([^)]*)\)", raw):
            if not mu.group(1).strip().startswith("#"):
                fails.append(f"SVG 安全 {rel}: 非内部 url() 引用 {mu.group(0)[:40]}")
        for attr in ("fill", "stroke", "stop-color", "flood-color"):
            for m in re.finditer(rf'(?<![\w-]){attr}="([^"]*)"', raw):
                v = m.group(1).strip()
                if not v:
                    continue
                mu = re.fullmatch(r"url\(#([\w.-]+)\)", v)
                if mu:
                    # 内部图案/渐变引用：其组成颜色已由本循环的字面 hex 检查覆盖
                    if f'id="{mu.group(1)}"' not in raw:
                        fails.append(f"SVG 安全 {rel}: url 引用悬空 #{mu.group(1)}")
                elif not COLOR_VAL_RE.match(v):
                    fails.append(f"SVG 安全 {rel}: 非字面颜色 {attr}={v!r}")
                elif v.startswith("#") and v not in PALETTE_OK:
                    fails.append(f"调色板 {rel}: 白名单外颜色 {attr}={v}")
        # 定义类元素必须被引用（未引用的 marker/pattern/gradient 视为死代码）
        for m in re.finditer(rf'<({"|".join(DEF_TAGS)})\b[^>]*\bid="([^"]+)"', raw):
            if len(re.findall(rf'\b{re.escape(m.group(2))}\b', raw)) <= 1:
                fails.append(f"死代码 {rel}: 未引用的 <{m.group(1)}> id={m.group(2)}")
        if 'data-license="CC-BY-4.0"' not in raw:
            fails.append(f"许可 {rel}: 缺 data-license=CC-BY-4.0")
        if 'data-copyright="ZengZichao"' not in raw:
            fails.append(f"许可 {rel}: 缺 data-copyright=ZengZichao")
        try:
            tree = safe_fromstring(raw)
        except Exception as e:  # noqa: BLE001
            fails.append(f"SVG 解析 {rel}: {e}")
            continue
        if has_cjk_text(tree):
            zh_with_text.add(str(p.relative_to(ASSETS)))
            ok = any(any(c in ff.get("font-family") for c in CJK_FALLBACKS)
                     for ff in tree.iter() if ff.get("font-family"))
            if not ok:
                fails.append(f"字体链 {rel}: 渲染 CJK 文本但 font-family 无 CJK 回退族")
        _new, below, _refused, _raised = legibility.process(raw, fix=False)
        for f in below:
            fails.append(f"字号 {rel}: {f[0]} < 下限 {f[1]} ({f[2]!r})")
        info = fix_label_overlap.analyze(raw)
        if info:
            pairs, boxes, vw, vh = info
            for i, j in pairs:
                fails.append(f"标签重叠 {rel}: {boxes[i][0][:16]!r} × {boxes[j][0][:16]!r}")
            if vw is not None:
                for content, _el, box, _m, _fs in boxes:
                    if box[0] < -0.5 or box[1] < -0.5 or box[2] > vw + 0.5 or box[3] > vh + 0.5:
                        fails.append(f"文字出画 {rel}: {content[:20]!r} "
                                     f"box x[{box[0]:.0f}..{box[2]:.0f}] y[{box[1]:.0f}..{box[3]:.0f}] "
                                     f"viewBox {vw:g}×{vh:g}")
    # zh/en 配对完整性：中文渲染素材必须有 .en 兄弟；.en 必须有中文母本且自身无 CJK
    for rel in sorted(zh_with_text):
        en_rel = rel.replace(".svg", ".en.svg")
        if en_rel not in en_files:
            fails.append(f"zh-en 配对 {rel}: 缺 {en_rel}")
    for rel in sorted(en_files):
        zh_rel = rel.replace(".en.svg", ".svg")
        if not (ASSETS / zh_rel).exists():
            fails.append(f"zh-en 配对 {rel}: 母本 {zh_rel} 不存在")
    return n_svg, n_en


def check_manifests(fails):
    top = load_json(ASSETS / "manifest.json")
    for k in ("license", "license_uri", "attribution", "total"):
        if not top.get(k):
            fails.append(f"manifest: 顶层缺 {k}")
    manifest_files = set()
    en_refs = set()
    n_items = 0
    disk_total = 0
    names_zh = Counter()
    names_en = Counter()
    cat_ids = set()
    for catman in top["categories"]:
        cdir = ASSETS / catman["id"]
        if catman["id"] in cat_ids:
            fails.append(f"manifest: 大类重复 {catman['id']}")
        cat_ids.add(catman["id"])
        cm = load_json(cdir / "manifest.json")
        ndisk = len([p for p in cdir.rglob("*.svg") if not p.name.endswith(".en.svg")])
        disk_total += ndisk
        if cm.get("count") != ndisk:
            fails.append(f"manifest: {catman['id']} count {cm.get('count')} 与磁盘主素材 {ndisk} 不符")
        if catman.get("count") != ndisk:
            fails.append(f"manifest: 顶层 categories 中 {catman['id']} count "
                         f"{catman.get('count')} 与磁盘主素材 {ndisk} 不符")
        for sub in cm["subdirs"]:
            sdir = cdir / sub["id"]
            sm = load_json(sdir / "manifest.json")
            sub_disk = len([p for p in sdir.glob("*.svg") if not p.name.endswith(".en.svg")])
            if sub.get("count") != len(sm["items"]):
                fails.append(f"manifest: {catman['id']}/{sub['id']} count {sub.get('count')} "
                             f"与条目 {len(sm['items'])} 不符")
            if sub.get("count") != sub_disk:
                fails.append(f"manifest: {catman['id']}/{sub['id']} count {sub.get('count')} "
                             f"与磁盘主素材 {sub_disk} 不符")
            for it in sm["items"]:
                n_items += 1
                names_zh[it.get("name_zh", "")] += 1
                names_en[it.get("name_en", "")] += 1
                for k in REQUIRED_ITEM_FIELDS:
                    v = it.get(k)
                    if v is None or v == "" or (k == "tags" and len(v) < 3):
                        fails.append(
                            f"manifest: {sm['category']}/{sm['subdir']}/{it.get('file')} 字段 {k} 缺失或不足")
                if it.get("series") not in SERIES_OK:
                    fails.append(f"manifest: 非法 series {it.get('series')}")
                if it.get("format") not in FORMAT_OK:
                    fails.append(f"manifest: 非法 format {it.get('format')}")
                for fld in ("name_zh", "name_en", "desc"):
                    val = it.get(fld, "") or ""
                    who = f"{sm['category']}/{sm['subdir']}/{it.get('file')}"
                    if fld == "name_en" and CJK_IN_EN.search(val):
                        fails.append(f"manifest: {who} 的 name_en 含非英文字符 {val[:40]!r}")
                    if fld != "name_en" and EDIT_RESIDUE.search(val):
                        fails.append(f"manifest: {who} 的 {fld} 含复核批注残留 {val[:40]!r}")
                    if fld == "name_zh" and re.search(r"\s->\s", val):
                        fails.append(f"manifest: {who} 的 name_zh 含未落盘的改名字段 {val[:40]!r}")
                desc = (it.get("desc") or "").strip()
                who = f"{sm['category']}/{sm['subdir']}/{it.get('file')}"
                if not CJK_IN_EN.search(desc):
                    fails.append(f"manifest: {who} 的 desc 不含中文 {desc[:40]!r}")
                if re.search(r"(?:关键词|Keywords)\s*[:：]", desc):
                    fails.append(f"manifest: {who} 的 desc 含关键词残留")
                if len(desc) < 10:
                    fails.append(f"manifest: {who} 的 desc 少于 10 字 {desc!r}")
                fp = cdir / sub["id"] / it["file"]
                if not fp.exists():
                    fails.append(f"manifest: 条目文件不存在 {fp.relative_to(ASSETS)}")
                manifest_files.add(str(fp.relative_to(ASSETS)))
                if it.get("en"):
                    ep = cdir / sub["id"] / it["en"]
                    if not ep.exists():
                        fails.append(f"manifest: en 配对不存在 {ep.relative_to(ASSETS)}")
                    en_refs.add(str(ep.relative_to(ASSETS)))
    if top.get("total") != disk_total:
        fails.append(f"manifest: 顶层 total {top.get('total')} 与磁盘主素材 {disk_total} 不符")
    if top.get("total") != n_items:
        fails.append(f"manifest: 顶层 total {top.get('total')} 与条目 {n_items} 不符")
    for name, c in names_zh.items():
        if c > 1:
            fails.append(f"manifest: 展示名 name_zh 全库重名 {name!r} ×{c}")
    for name, c in names_en.items():
        if c > 1:
            fails.append(f"manifest: 展示名 name_en 全库重名 {name!r} ×{c}")
    for p in ASSETS.rglob("*.svg"):
        rel = str(p.relative_to(ASSETS))
        if rel in manifest_files or rel in en_refs:
            continue
        if p.name.endswith(".en.svg"):
            fails.append(f"manifest: en 变体未登记 {rel}")
        else:
            fails.append(f"manifest: 素材未登记 {rel}")
    return n_items


def _root_tag(raw: str) -> str:
    m = re.search(r"<svg\b[^>]*>", raw)
    return m.group(0) if m else ""


def check_specs(fails):
    """manifest <-> SVG 规格一致性：画布、图标 series/线宽/currentColor、描述质量。"""
    top = load_json(ASSETS / "manifest.json")
    n = 0
    for catman in top["categories"]:
        cdir = ASSETS / catman["id"]
        cm = load_json(cdir / "manifest.json")
        for sub in cm["subdirs"]:
            sm = load_json(cdir / sub["id"] / "manifest.json")
            for it in sm["items"]:
                n += 1
                fp = cdir / sub["id"] / it["file"]
                if not fp.exists():
                    continue
                raw = fp.read_text(encoding="utf-8")
                who = f"{sm['category']}/{sm['subdir']}/{it['file']}"
                mv = re.search(r'viewBox="([^"]+)"', _root_tag(raw))
                if not mv:
                    fails.append(f"画布 {who}: 缺 viewBox")
                else:
                    a = [float(x) for x in mv.group(1).replace(",", " ").split()]
                    b = [float(x) for x in str(it.get("canvas", "")).replace(",", " ").split()]
                    if len(a) != 4 or len(b) != 4 or any(abs(x - y) > 1e-6 for x, y in zip(a, b)):
                        fails.append(f"画布 {who}: viewBox {mv.group(1)} != manifest {it.get('canvas')}")
                if it.get("format") == "icon" and (it.get("series") != "icon24"
                                                   or it.get("canvas") != "0 0 24 24"):
                    fails.append(f"图标规范 {who}: format=icon 应为 series=icon24 / canvas 0 0 24 24")
                if it.get("series") == "icon24" and it.get("canvas") != "0 0 24 24":
                    fails.append(f"图标规范 {who}: icon24 画布应为 0 0 24 24")
                d = (it.get("desc") or "").strip()
                if len(d) < 5 or d in DESC_PLACEHOLDER:
                    fails.append(f"描述 {who}: 过短或为占位 {d!r}")
                mdesc = re.search(r"<desc[^>]*>(.*?)</desc>", raw, re.S)
                svg_desc = html.unescape(mdesc.group(1)) if mdesc else ""
                norm = lambda s: re.sub(r"\s+", " ", s).strip()  # noqa: E731
                if norm(svg_desc) != norm(d):
                    fails.append(f"描述 {who}: SVG <desc> 与 manifest.desc 不一致 "
                                 f"({norm(svg_desc)[:40]!r} != {norm(d)[:40]!r})")
                attrs = dict(re.findall(r'([\w:-]+)="([^"]*)"', _root_tag(raw)))
                attrs = {k: html.unescape(v) for k, v in attrs.items()}
                if attrs.get("data-cat") != it.get("category"):
                    fails.append(f"元数据 {who}: data-cat={attrs.get('data-cat')!r} "
                                 f"!= {it.get('category')!r}")
                if attrs.get("data-series") != it.get("series"):
                    fails.append(f"元数据 {who}: data-series={attrs.get('data-series')!r} "
                                 f"!= {it.get('series')!r}")
                if f"sciglyph-{it.get('series')}" not in (attrs.get("class") or "").split():
                    fails.append(f"元数据 {who}: class 缺 sciglyph-{it.get('series')}")
                if attrs.get("data-name-zh") != it.get("name_zh"):
                    fails.append(f"元数据 {who}: data-name-zh 与 manifest 不一致")
                if attrs.get("data-name-en") != it.get("name_en"):
                    fails.append(f"元数据 {who}: data-name-en 与 manifest 不一致")
                if attrs.get("data-tags") != ",".join(it.get("tags") or []):
                    fails.append(f"元数据 {who}: data-tags 与 manifest.tags 不一致")
                if it.get("format") == "icon":
                    if "currentColor" not in raw:
                        fails.append(f"图标规范 {who}: 主墨色未使用 currentColor")
                    widths = set(re.findall(r'stroke-width="([^"]+)"', raw))
                    allowed = ICON_W_SCALED_OK if 'transform="scale(0.5)"' in raw else ICON_W_OK
                    bad = widths - allowed
                    if bad:
                        fails.append(f"图标规范 {who}: 非法线宽 {sorted(bad)}")
    return n


def check_accessibility(fails):
    """全量可访问性元数据 + en 变体 desc/渲染文本不得含中文 + zh/en 非文本结构一致。"""
    for p in sorted(ASSETS.rglob("*.svg")):
        rel = p.relative_to(ASSETS).as_posix()
        raw = p.read_text(encoding="utf-8")
        tag = _root_tag(raw)
        if "<desc" not in raw:
            fails.append(f"可访问性 {rel}: 缺 <desc>")
        if 'role="img"' not in tag:
            fails.append(f"可访问性 {rel}: 缺 role=img")
        if "aria-labelledby" not in tag:
            fails.append(f"可访问性 {rel}: 缺 aria-labelledby")
        if not re.search(r'(?<![\w-])width="', tag) or not re.search(r'(?<![\w-])height="', tag):
            fails.append(f"可访问性 {rel}: 缺 width/height")
        ids = set(re.findall(r'\bid="([^"]+)"', raw))
        al = re.search(r'aria-labelledby="([^"]+)"', tag)
        if al:
            for tok in al.group(1).split():
                if tok not in ids:
                    fails.append(f"可访问性 {rel}: aria-labelledby 悬空引用 {tok}")
        if p.name.endswith(".en.svg"):
            m = re.search(r"<desc[^>]*>(.*?)</desc>", raw, re.S)
            if m and CJK_IN_EN.search(m.group(1)):
                fails.append(f"双语 {rel}: <desc> 仍含中文")
            body = raw.split("</desc>", 1)[-1]
            if CJK_IN_EN.search(re.sub(r"<[^>]+>", "", body)):
                fails.append(f"双语 {rel}: 渲染文本仍含中文")
            zh = p.with_name(p.name.replace(".en.svg", ".svg"))
            if zh.exists():
                def shape(path):
                    c = Counter()
                    for e in safe_fromstring(path.read_text(encoding="utf-8")).iter():
                        t = e.tag.split("}")[-1]
                        if t not in ("text", "tspan", "line"):
                            c[t] += 1
                    return c
                if shape(zh) != shape(p):
                    fails.append(f"双语 {rel}: 与中文母本非文本结构不一致（允许换行与引线）")


def check_symmetry(fails):
    targets = symmetry.DEFAULT_TARGETS
    if not targets:
        fails.append("对称校验: 未找到辐射三叶/生物危害标志")
        return
    nfail = 0
    for rel in targets:
        p = ROOT / rel
        if not p.exists():
            fails.append(f"对称校验: 目标不存在 {rel}")
            nfail += 1
            continue
        ok, msg = symmetry.check(p, 3, 0.25)
        print(f"      [{'PASS' if ok else 'FAIL'}] {rel}: {msg}")
        if ok is False:
            nfail += 1
    if nfail:
        fails.append(f"安全标志旋转对称: {nfail} 项未过")


def _utf8_stdout():
    # Windows 控制台默认 GBK，闸门输出里的 ✓ / 中文会抛 UnicodeEncodeError
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def check_renderable(fails):
    """图元是否真的会被渲染：xmlns / 属性错配 / 零面积不可见 / 宽高比与 viewBox 失配。"""
    n = 0
    for f in sorted(ASSETS.glob("*/*/*.svg")):
        n += 1
        issues, _ = scan_structure.scan(f)
        rel = f.relative_to(ROOT).as_posix()
        for i in issues:
            fails.append(f"可渲染性 {rel}: {i}")
    return n


def main(argv=None):
    _utf8_stdout()
    ap = argparse.ArgumentParser(description="新结构总闸门")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)

    fails = []
    cats = check_structure(fails)
    n_named = check_naming(fails)
    n_manifest = check_manifests(fails)
    n_specs = check_specs(fails)
    check_accessibility(fails)
    n_svg, n_en = check_svg_safety(fails)
    check_symmetry(fails)

    n_struct = check_renderable(fails)

    print("=" * 62)
    print(f"大类 {len(cats)} · 命名扫描 {n_named} · 规格校验 {n_specs} · SVG {n_svg}（.en.svg {n_en}）· manifest 条目 {n_manifest}")
    if args.list:
        for cat in cats:
            subs = sorted(d.name for d in (ASSETS / cat).iterdir() if d.is_dir())
            n = len([p for p in (ASSETS / cat).rglob("*.svg") if not p.name.endswith(".en.svg")])
            print(f"  {cat}: {n} 素材 · {len(subs)} 子目录")
    if fails:
        uniq = Counter(fails)
        print(f"\n未通过 {len(fails)} 项（去重 {len(uniq)} 类）：")
        for f, c in uniq.most_common(60):
            print("  ✗", f"{f} ×{c}" if c > 1 else f)
        if len(uniq) > 60:
            print(f"  …另有 {len(uniq) - 60} 类，略")
        return 1
    print("全部通过 ✓")
    return 0


if __name__ == "__main__":
    sys.exit(main())
