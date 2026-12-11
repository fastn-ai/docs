#!/usr/bin/env python3
"""Convert the GitBook source in the repo root into Starlight content.

Reads SUMMARY.md (the published page set and the navigation), every published
page, and the redirects in .gitbook.yaml. Writes:

  site/src/content/docs/**   one Markdown page per published GitBook page
  site/src/sidebar.json      the Starlight sidebar, built from SUMMARY.md
  site/public/_redirects     the GitBook redirects, for Cloudflare Workers

Run from anywhere: python3 site/scripts/convert.py
"""
import html
import json
import os
import posixpath
import re
import sys
from urllib.parse import quote

import yaml

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SITE)
OUT = os.path.join(SITE, "src", "content", "docs")
REPO_URL = "https://github.com/fastn-ai/docs/blob/main/"

HINT = {"info": "note", "success": "tip", "warning": "caution", "danger": "danger"}


# GitBook builds each page's URL from SUMMARY.md, not from the file path:
# /<section heading slug>/<ancestor page slugs>/<page slug>, where a page slug is
# the file name, or the folder name for a README. The site's first page is "/".
# parse_summary() fills URLS; it matches the live sitemap exactly.
URLS = {}
SECTION_FIRST = {}


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def page_slug(md_path):
    base = posixpath.basename(md_path)[:-3]
    if base == "README":
        parent = posixpath.basename(posixpath.dirname(md_path))
        return parent or "readme"
    return base


def url_for(md_path):
    return URLS[md_path]


def out_path_for(md_path):
    url = URLS[md_path]
    return "index.md" if url == "/" else url[1:] + ".md"


# ---------------------------------------------------------------- SUMMARY.md

def parse_summary():
    """Return (sections, ordered page list).

    sections: [{label, nodes}] where node = {label, path, children}.
    """
    sections, stack = [], []
    current = None
    for line in open(os.path.join(ROOT, "SUMMARY.md"), encoding="utf-8"):
        line = line.rstrip("\n")
        m = re.match(r"^## (.+)$", line)
        if m:
            current = {"label": m.group(1).strip(), "nodes": []}
            sections.append(current)
            stack = []
            continue
        m = re.match(r"^(\s*)[*-] \[([^\]]+)\]\(([^)]+)\)", line)
        if not m:
            continue
        if current is None:
            current = {"label": "", "nodes": []}
            sections.append(current)
        indent = len(m.group(1).replace("\t", "  "))
        node = {"label": m.group(2), "path": m.group(3).strip(), "children": [], "indent": indent}
        while stack and stack[-1]["indent"] >= indent:
            stack.pop()
        (stack[-1]["children"] if stack else current["nodes"]).append(node)
        stack.append(node)
    pages = []

    def walk(nodes):
        for n in nodes:
            pages.append(n)
            walk(n["children"])

    for s in sections:
        walk(s["nodes"])

    def assign(nodes, prefix):
        for n in nodes:
            url = f"{prefix}/{page_slug(n['path'])}"
            if not URLS:
                url = "/"
            URLS.setdefault(n["path"], url)
            assign(n["children"], url if url != "/" else prefix)

    for s in sections:
        prefix = "/" + slugify(s["label"]) if s["label"] else ""
        assign(s["nodes"], prefix)
        if s["nodes"] and prefix:
            SECTION_FIRST[prefix] = URLS[s["nodes"][0]["path"]]
    return sections, pages


# ---------------------------------------------------------------- page body

FENCE = re.compile(r"^(\s*)(```|~~~)")


def split_fences(text):
    """Yield (is_code, chunk) so transforms skip fenced code."""
    out, buf, in_code, marker = [], [], False, None
    for line in text.split("\n"):
        m = FENCE.match(line)
        if m and (not in_code or line.strip().startswith(marker)):
            if not in_code:
                if buf:
                    out.append((False, "\n".join(buf)))
                buf, in_code, marker = [line], True, m.group(2)
            else:
                buf.append(line)
                out.append((True, "\n".join(buf)))
                buf, in_code, marker = [], False, None
            continue
        buf.append(line)
    if buf:
        out.append((in_code, "\n".join(buf)))
    return out


def resolve(src_md, target):
    """Map a link target in src_md to a site URL. Returns None to leave as is."""
    if not target or target.startswith(("http:", "https:", "mailto:", "#", "/", "data:", "tel:")):
        return None
    path, _, frag = target.partition("#")
    path = path.replace("%20", " ")
    base = posixpath.dirname(src_md)
    full = posixpath.normpath(posixpath.join(base, path)) if path else src_md
    if full.startswith(".gitbook/assets/"):
        rest = full[len(".gitbook/assets/"):]
        return "/assets/" + quote(rest)
    if full.endswith(".md") or full.endswith("/") or os.path.isdir(os.path.join(ROOT, full)):
        if not full.endswith(".md"):
            full = full.rstrip("/") + "/README.md"
        if full in PUBLISHED:
            return url_for(full) + ("#" + frag if frag else "")
        return REPO_URL + quote(full) + ("#" + frag if frag else "")
    return None


MD_LINK = re.compile(r"(!?\[(?:[^\[\]]|\[[^\]]*\])*\]\()(<[^>]+>|[^)\s]+)((?:\s+\"[^\"]*\")?\))")
HTML_ATTR = re.compile(r"""\b(src|href)=(["'])([^"']+)\2""")


def rewrite_links(src_md, chunk):
    def md(m):
        raw = m.group(2)
        target = raw[1:-1] if raw.startswith("<") else raw
        new = resolve(src_md, target)
        if new is None:
            return m.group(0)
        return m.group(1) + new + m.group(3)

    def html(m):
        new = resolve(src_md, m.group(3))
        if new is None:
            return m.group(0)
        return f"{m.group(1)}={m.group(2)}{new}{m.group(2)}"

    chunk = MD_LINK.sub(md, chunk)
    return HTML_ATTR.sub(html, chunk)


def block(line_indent, tag):
    """An HTML wrapper line, padded with blank lines so Markdown inside parses."""
    return f"\n{line_indent}{tag}\n"


def convert_blocks(chunk):
    def sub(pattern, fn):
        nonlocal chunk
        chunk = re.sub(pattern, fn, chunk, flags=re.M)

    sub(r'^([ \t]*)\{% hint style="(\w+)" %\}[ \t]*\n?', lambda m: f"\n{m.group(1)}:::{HINT.get(m.group(2), 'note')}\n{m.group(1)}")
    sub(r"^([ \t]*)\{% endhint %\}", lambda m: f"{m.group(1)}:::\n")
    sub(r"[ \t]*\{% endhint %\}", lambda m: "\n:::\n")
    sub(r"^([ \t]*)\{% stepper %\}[ \t]*$", lambda m: block(m.group(1), '<div class="gb-stepper">'))
    sub(r"^([ \t]*)\{% endstepper %\}[ \t]*$", lambda m: block(m.group(1), "</div>"))
    sub(r"^([ \t]*)\{% step %\}[ \t]*$", lambda m: block(m.group(1), '<div class="gb-step">'))
    sub(r"^([ \t]*)\{% endstep %\}[ \t]*$", lambda m: block(m.group(1), "</div>"))
    sub(r"^([ \t]*)\{% tabs %\}[ \t]*$", lambda m: block(m.group(1), '<div class="gb-tabs">'))
    sub(r"^([ \t]*)\{% endtabs %\}[ \t]*$", lambda m: block(m.group(1), "</div>"))
    sub(r'^([ \t]*)\{% tab title="([^"]*)" %\}[ \t]*$', lambda m: block(m.group(1), f'<div class="gb-tab" data-title="{m.group(2)}">'))
    sub(r"^([ \t]*)\{% endtab %\}[ \t]*$", lambda m: block(m.group(1), "</div>"))
    sub(r'\{% content-ref url="[^"]*" %\}(.*?)\{% endcontent-ref %\}',
        lambda m: f'<div class="gb-card">\n\n{m.group(1).strip()}\n\n</div>')
    sub(r'\{% embed url="([^"]+)" %\}', lambda m: f"[{m.group(1)}]({m.group(1)})")
    chunk = re.sub(r"\n{3,}", "\n\n", chunk)
    return chunk


FIGURE = re.compile(r"<figure>\s*<img ((?:[^>\"]|\"[^\"]*\")*?)/?>\s*(?:<figcaption>(.*?)</figcaption>)?\s*</figure>", re.S)
IMG = re.compile(r"<img ((?:[^>\"]|\"[^\"]*\")*?)/?>")


def attr(attrs, name):
    m = re.search(rf'\b{name}="([^"]*)"', attrs)
    return html.unescape(m.group(1)) if m else ""


def md_image(attrs, caption=""):
    alt = attr(attrs, "alt").replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")
    src = attr(attrs, "src").replace(" ", "%20").replace("(", "%28").replace(")", "%29")
    cap = html.unescape(re.sub(r"<[^>]+>", "", caption or "")).strip()
    cap = " ".join(cap.split()).replace('"', '\\"')
    return f'![{alt}]({src} "{cap}")' if cap else f"![{alt}]({src})"


CARD_TABLE = re.compile(r'<table data-view="cards">(.*?)</table>', re.S)


def cards(chunk):
    """GitBook card tables -> a grid of link cards (<div class="gb-cards">)."""
    def one(m):
        body = m.group(1)
        heads = re.findall(r"<th(?:\s([^>]*))?>", body)
        target = next((i for i, h in enumerate(heads) if "data-card-target" in h), None)
        out = []
        for row in re.findall(r"<tr>(.*?)</tr>", body, re.S):
            cells = re.findall(r"<td>(.*?)</td>", row, re.S)
            if not cells:
                continue
            href = ""
            if target is not None and target < len(cells):
                a = re.search(r'href="([^"]+)"', cells[target])
                href = a.group(1) if a else ""
                cells = cells[:target] + cells[target + 1:]
            title, rest = cells[0], " ".join(c for c in cells[1:] if c.strip())
            inner = f'<span class="gb-cards-title">{title}</span><span class="gb-cards-text">{rest}</span>'
            out.append(f'<a class="gb-cards-item" href="{href}">{inner}</a>' if href else f'<div class="gb-cards-item">{inner}</div>')
        return '<div class="gb-cards">\n' + "\n".join(out) + "\n</div>"
    return CARD_TABLE.sub(one, chunk)


def images_to_markdown(chunk):
    """GitBook <figure>/<img> HTML -> Markdown images; the caption becomes the title.

    TinaCMS shows Markdown images as images (HTML only as code), and it cannot
    save HTML that sits inside a list item. rehype-figure turns a titled image
    back into <figure><figcaption> on the site.
    """
    chunk = FIGURE.sub(lambda m: md_image(m.group(1), m.group(2)), chunk)
    return IMG.sub(lambda m: md_image(m.group(1)), chunk)


def convert_page(src_md, label):
    text = open(os.path.join(ROOT, src_md), encoding="utf-8").read().replace("\r\n", "\n")
    fm = {}
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        fm = yaml.safe_load(text[4:end]) or {}
        text = text[end + 4:].lstrip("\n")

    title = None
    m = re.match(r"^# (.+?)\s*(<a [^>]*></a>)?\s*\n", text)
    if m:
        title = m.group(1).strip()
        text = text[m.end():].lstrip("\n")
    title = title or label

    parts = []
    for is_code, chunk in split_fences(text):
        if not is_code:
            chunk = convert_blocks(chunk)
            chunk = cards(chunk)
            chunk = rewrite_links(src_md, chunk)
            chunk = images_to_markdown(chunk)
        parts.append(chunk)
    body = "\n".join(parts).strip() + "\n"

    meta = {"title": title}
    if fm.get("description"):
        meta["description"] = " ".join(str(fm["description"]).split())
    layout = fm.get("layout") or {}
    if (layout.get("tableOfContents") or {}).get("visible") is False:
        meta["tableOfContents"] = False
    if (layout.get("description") or {}).get("visible") is False:
        meta["hideDescription"] = True
    if fm.get("hidden"):
        meta["hidden"] = True
    meta["gitbook"] = src_md

    head = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000)
    return f"---\n{head}---\n\n{body}", meta


# ---------------------------------------------------------------- sidebar

def sidebar_items(nodes, hidden, depth):
    items = []
    for n in nodes:
        kids = sidebar_items(n["children"], hidden, depth + 1)
        own = None if n["path"] in hidden else {"label": n["label"], "link": url_for(n["path"])}
        if kids:
            group = {"label": n["label"], "collapsed": True, "items": ([{"label": "Overview", "link": own["link"]}] if own else []) + kids}
            items.append(group)
        elif own:
            items.append(own)
    return items


def main():
    global PUBLISHED
    sections, pages = parse_summary()
    PUBLISHED = {p["path"] for p in pages}
    missing = [p for p in PUBLISHED if not os.path.exists(os.path.join(ROOT, p))]
    if missing:
        sys.exit(f"SUMMARY.md points at missing files: {missing[:5]}")

    # Remove pages this script wrote before (they carry a gitbook: key), so a
    # page dropped from SUMMARY.md disappears. Hand-written pages are kept.
    for dirpath, _, files in os.walk(OUT):
        for f in files:
            fp = os.path.join(dirpath, f)
            if f.endswith(".md") and "\ngitbook: " in open(fp, encoding="utf-8").read(4000):
                os.remove(fp)
    for dirpath, dirs, files in sorted(os.walk(OUT), reverse=True):
        if dirpath != OUT and not os.listdir(dirpath):
            os.rmdir(dirpath)
    hidden, seen = set(), set()
    for p in pages:
        if p["path"] in seen:
            continue
        seen.add(p["path"])
        page, meta = convert_page(p["path"], p["label"])
        if meta.get("hidden"):
            hidden.add(p["path"])
        dest = os.path.join(OUT, out_path_for(p["path"]))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(page)

    sidebar = []
    for s in sections:
        items = sidebar_items(s["nodes"], hidden, 0)
        if s["label"]:
            sidebar.append({"label": s["label"], "items": items})
        else:
            sidebar.extend(items)
    json.dump(sidebar, open(os.path.join(SITE, "src", "sidebar.json"), "w"), indent=1)

    cfg = yaml.safe_load(open(os.path.join(ROOT, ".gitbook.yaml"), encoding="utf-8")) or {}
    lines, bad = [], []
    for src, dst in (cfg.get("redirects") or {}).items():
        dst = posixpath.normpath(dst)
        if dst not in PUBLISHED:
            bad.append((src, dst))
            continue
        if f"/{src.strip('/')}" in SECTION_FIRST:
            continue  # the live site sends a section URL to its first page instead
        lines.append(f"/{src.strip('/')} {url_for(dst)} 301")
    # GitBook sends a bare section URL (/build) to the section's first page.
    for prefix, first in SECTION_FIRST.items():
        if prefix != first:
            lines.append(f"{prefix} {first} 302")
    # Cloudflare treats every rule after a placeholder (:name) or splat as dynamic,
    # and allows only 100 dynamic rules, so those go last.
    lines.sort(key=lambda l: bool(re.search(r"[:*]", l.split()[0])))
    os.makedirs(os.path.join(SITE, "public"), exist_ok=True)
    open(os.path.join(SITE, "public", "_redirects"), "w").write("\n".join(lines) + "\n")

    print(f"pages {len(seen)}  hidden {len(hidden)}  redirects {len(lines)}  redirects to unpublished {len(bad)}")
    for b in bad[:10]:
        print("  unpublished redirect target:", b)


PUBLISHED = set()
if __name__ == "__main__":
    main()
