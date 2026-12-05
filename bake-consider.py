#!/usr/bin/env python3
"""Bake slug pages for askquill.to/consider/<slug>

Reads *.org in this directory with #+PUBLIC: t.
Slug: #+SLUG: then #+ATOM:.
Writes ./site/index.html and ./site/<slug>/index.html
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
PUBLIC_RE = re.compile(r"^#\+PUBLIC:\s*t\s*$", re.I | re.M)
TITLE_RE = re.compile(r"^#\+TITLE:\s*(.+)$", re.I | re.M)
SLUG_RE = re.compile(r"^#\+SLUG:\s*(\S+)", re.I | re.M)
ATOM_RE = re.compile(r"^#\+ATOM:\s*(\S+)", re.I | re.M)
CITE_RE = re.compile(r"^#\+CITE:\s*(.+)$", re.I | re.M)
SLUG_OK = re.compile(r"^[a-z0-9][a-z0-9-]*$")

CSS = """
:root { color-scheme: dark; }
html, body { margin: 0; background: #0b0b0c; color: #e8e4dc; }
body { font: 18px/1.5 "Iowan Old Style", "Palatino Linotype", Palatino, serif;
       max-width: 40em; padding: 2.5rem 1.25rem 4rem; }
a { color: #c9b896; }
h1 { font-size: 1.6rem; font-weight: 600; line-height: 1.25; }
h2 { font-size: 1.1rem; margin-top: 2rem; letter-spacing: .04em; }
pre, code { font-family: ui-monospace, "Cascadia Code", monospace; font-size: .9rem; }
pre { white-space: pre-wrap; background: #161618; padding: 1rem; overflow-x: auto; }
blockquote { margin: 1rem 0; padding-left: 1rem; border-left: 2px solid #c9b896; }
.nav { font-size: .9rem; opacity: .75; margin-bottom: 2rem; }
footer { margin-top: 3rem; font-size: .85rem; opacity: .6; }
ul { padding-left: 1.2rem; }
"""


def inline(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def org_body_to_html(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    in_props = False
    in_src = False
    src: list[str] = []
    para: list[str] = []

    def flush_para() -> None:
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < n:
        ln = lines[i]
        if ln.startswith(":PROPERTIES:"):
            in_props = True
            i += 1
            continue
        if in_props:
            if ln.startswith(":END:"):
                in_props = False
            i += 1
            continue
        if ln.startswith("#+begin_src") or ln.startswith("#+BEGIN_SRC"):
            flush_para()
            in_src = True
            src = []
            i += 1
            continue
        if ln.startswith("#+end_src") or ln.startswith("#+END_SRC"):
            out.append("<pre>" + html.escape("\n".join(src)) + "</pre>")
            in_src = False
            i += 1
            continue
        if in_src:
            src.append(ln)
            i += 1
            continue
        if ln.startswith("#+begin_quote") or ln.startswith("#+BEGIN_QUOTE"):
            flush_para()
            q: list[str] = []
            i += 1
            while i < n and not lines[i].upper().startswith("#+END_QUOTE"):
                q.append(lines[i])
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(x.strip() for x in q if x.strip())) + "</p></blockquote>")
            i += 1
            continue
        if ln.startswith("#+") or ln.startswith("# "):
            i += 1
            continue
        if ln.startswith("* "):
            flush_para()
            out.append("<h2>" + inline(ln[2:].strip()) + "</h2>")
            i += 1
            continue
        if ln.startswith("- "):
            flush_para()
            items = []
            while i < n and lines[i].startswith("- "):
                items.append("<li>" + inline(lines[i][2:].strip()) + "</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if ln.startswith(("1. ", "2. ", "3. ", "4. ", "5. ")):
            flush_para()
            items = []
            while i < n and re.match(r"^\d+\. ", lines[i]):
                items.append("<li>" + inline(re.sub(r"^\d+\.\s*", "", lines[i])) + "</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
        if not ln.strip():
            flush_para()
            i += 1
            continue
        para.append(ln.strip())
        i += 1
    flush_para()
    return "\n".join(out)


def page(title: str, body: str, cite: str = "") -> str:
    foot = f'<footer>{html.escape(cite)}</footer>' if cite else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(title)}</title>
<style>{CSS}</style>
</head>
<body>
<p class="nav"><a href="/consider/">askquill.to/consider</a></p>
<h1>{inline(title)}</h1>
{body}
{foot}
</body>
</html>
"""


def index_page(nodes: list[dict]) -> str:
    items = "".join(
        f'<li><a href="/consider/{html.escape(n["slug"])}/">{html.escape(n["title"])}</a></li>'
        for n in nodes
    )
    body = f"<p>ask quill to consider.</p><ul>{items}</ul>"
    return page("consider", body)


def parse(path: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    if not PUBLIC_RE.search(text):
        return None
    title_m = TITLE_RE.search(text)
    title = title_m.group(1).strip() if title_m else path.stem
    slug_m = SLUG_RE.search(text) or ATOM_RE.search(text)
    if not slug_m:
        print(f"skip (no #+SLUG:/#+ATOM:) {path.name}")
        return None
    slug = slug_m.group(1).strip().lower()
    if not SLUG_OK.match(slug):
        raise SystemExit(f"bad slug {slug} in {path.name}")
    cite_m = CITE_RE.search(text)
    cite = cite_m.group(1).strip() if cite_m else ""
    return {
        "slug": slug,
        "title": title,
        "cite": cite,
        "html": org_body_to_html(text),
        "path": path,
    }


def main() -> None:
    if SITE.exists():
        import shutil
        shutil.rmtree(SITE)
    SITE.mkdir()
    (SITE / ".nojekyll").write_text("")
    nodes = []
    for p in sorted(ROOT.glob("*.org")):
        n = parse(p)
        if n:
            nodes.append(n)
    if not nodes:
        raise SystemExit("no public slugs")
    (SITE / "index.html").write_text(index_page(nodes), encoding="utf-8")
    for n in nodes:
        d = SITE / n["slug"]
        d.mkdir()
        (d / "index.html").write_text(page(n["title"], n["html"], n["cite"]), encoding="utf-8")
        print(f"baked /consider/{n['slug']}/  ←  {n['path'].name}")
    print(f"baked {len(nodes)} consider pages → {SITE}")


if __name__ == "__main__":
    main()
