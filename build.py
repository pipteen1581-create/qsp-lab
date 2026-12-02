#!/usr/bin/env python3
"""
Build the lab website.

    python build.py            # build into _site/
    python build.py --serve    # build, open a preview at http://localhost:8000, rebuild on every save

You normally never need to edit this file: change things in content/ instead.
Requirements:  pip install -r requirements.txt   (jinja2, pyyaml, markdown)
"""
import datetime as dt
import html
import os
import re
import shutil
import sys
import threading
import time
from pathlib import Path

import markdown
import yaml
from jinja2 import ChainableUndefined, Environment, FileSystemLoader
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
TEMPLATES = ROOT / "templates"
STATIC = ROOT / "static"
OUT = ROOT / "_site"

# If the site lives in a sub-folder (e.g. https://user.github.io/lab-site/), set BASE_PATH=/lab-site
BASE_PATH = os.environ.get("BASE_PATH", "").rstrip("/")

TAG_LABELS = {
    "phage": "Phage therapy",
    "autophagy": "Autophagy",
    "pkpd": "PK/PD & disease modeling",
    "anesthesia": "Anesthesia & clinical data science",
    "methods": "Methods & software",
}


class ContentError(Exception):
    pass


# ── helpers ──────────────────────────────────────────────────────────────────

def load_yaml(name):
    path = CONTENT / name
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        where = f" (line {mark.line + 1})" if mark else ""
        raise ContentError(
            f"content/{name}{where}: this file is not valid YAML.\n"
            f"  Usual causes: wrong indentation, a missing space after ':' or '-',\n"
            f"  or a title containing ': ' that is not wrapped in quotes.\n  Details: {e}"
        )


MD_EXT = ["extra", "attr_list", "sane_lists", "smarty"]


def md(text):
    return Markup(markdown.markdown(text or "", extensions=MD_EXT))


def md_inline(text):
    """Markdown for one line: no surrounding <p>."""
    out = markdown.markdown(str(text or ""), extensions=MD_EXT)
    return Markup(re.sub(r"^<p>(.*)</p>$", r"\1", out.strip(), flags=re.S))


def read_page(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", raw, re.S)
    if not m:
        raise ContentError(f"{path.relative_to(ROOT)}: must start with a '---' block (front matter).")
    try:
        meta = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as e:
        raise ContentError(f"{path.relative_to(ROOT)}: the block between '---' lines is not valid YAML.\n  {e}")
    meta["content"] = md(m.group(2))
    meta.setdefault("layout", "page")
    if "permalink" not in meta:
        raise ContentError(f"{path.relative_to(ROOT)}: add a 'permalink:' line, e.g. permalink: /about/")
    return meta


def highlight_authors(authors, names):
    s = html.escape(authors)
    for n in sorted(names, key=len, reverse=True):
        s = re.sub(rf"(?<![\w>])({re.escape(html.escape(n))})(?=[\s*ǂ†,.;]|$)", r"<strong>\1</strong>", s)
    return Markup(s)


def initials(name):
    parts = [p for p in re.split(r"[\s(]+", name) if p and p[0].isalpha()]
    return (parts[0][0] + (parts[1][0] if len(parts) > 1 else "")).upper()


def to_date(value, where):
    if isinstance(value, dt.date):
        return value
    try:
        return dt.date.fromisoformat(str(value))
    except ValueError:
        raise ContentError(f"{where}: date '{value}' must look like 2026-03-15")


# ── build ────────────────────────────────────────────────────────────────────

def build():
    site = load_yaml("site.yml")
    people = load_yaml("members.yml")
    pubs = load_yaml("publications.yml") or []
    news = load_yaml("news.yml") or []
    software = load_yaml("software.yml") if (CONTENT / "software.yml").exists() else []

    for i, p in enumerate(pubs):
        for key in ("year", "authors", "title", "journal"):
            if not p.get(key):
                raise ContentError(f"content/publications.yml: entry #{i + 1} ('{p.get('title', '?')}') is missing '{key}'")
        p["tags"] = p.get("tags") or []
        p["authors_html"] = highlight_authors(str(p["authors"]), site.get("highlight_authors", []))
    pubs.sort(key=lambda p: -int(p["year"]))  # stable: keeps file order within a year
    pub_years = []
    for p in pubs:
        if not pub_years or pub_years[-1][0] != p["year"]:
            pub_years.append((p["year"], []))
        pub_years[-1][1].append(p)

    for i, n in enumerate(news):
        if not n.get("title") or not n.get("date"):
            raise ContentError(f"content/news.yml: item #{i + 1} needs both 'date' and 'title'")
        raw = str(n["date"])
        month_only = bool(re.fullmatch(r"\d{4}-\d{2}", raw))
        n["date"] = to_date(raw + "-01" if month_only else n["date"], f"content/news.yml item #{i + 1}")
        n["date_long"] = n["date"].strftime("%B %Y" if month_only else "%B %d, %Y")
        n["date_short"] = n["date"].strftime("%b %Y" if month_only else "%b %d, %Y")
        n["body_html"] = md(n.get("body"))
    news.sort(key=lambda n: n["date"], reverse=True)

    pages = [read_page(p) for p in sorted((CONTENT / "pages").glob("*.md"))]
    research = next((p for p in pages if p["permalink"] == "/research/"), {})

    env = Environment(loader=FileSystemLoader(TEMPLATES), autoescape=True, undefined=ChainableUndefined,
                      trim_blocks=True, lstrip_blocks=True)
    env.filters.update(md=md, md_inline=md_inline, initials=initials)
    env.globals.update(
        site=site, people=people, software=software, pubs=pubs, pub_years=pub_years, news=news,
        themes=research.get("themes", []), tag_labels=TAG_LABELS,
        year=dt.date.today().year, built=dt.date.today(),
    )

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)

    outputs = []

    def render(template, permalink, **ctx):
        out_html = env.get_template(template).render(permalink=permalink, **ctx)
        if BASE_PATH:
            out_html = re.sub(r'(href|src|action)="/(?!/)', rf'\1="{BASE_PATH}/', out_html)
        dest = OUT / permalink.strip("/") / "index.html" if permalink.endswith("/") else OUT / permalink.lstrip("/")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(out_html, encoding="utf-8")
        outputs.append(permalink)

    for page in pages:
        render(f"{page['layout']}.html", page["permalink"], page=page)
    render("people.html", "/people/", page={"title": "People"})
    render("publications.html", "/publications/", page={"title": "Publications"})
    render("news.html", "/news/", page={"title": "News"})
    if software:
        render("software.html", "/software/", page={"title": "Software"})
    render("404.html", "/404.html", page={"title": "Page not found"})

    site_url = site.get("url", "").rstrip("/")
    for old, new in (site.get("redirects") or {}).items():
        target = BASE_PATH + new
        d = OUT / old.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(
            f'<!DOCTYPE html><meta charset="utf-8"><title>Moved</title>'
            f'<link rel="canonical" href="{site_url}{new}"><meta http-equiv="refresh" content="0; url={target}">'
            f'<p>This page has moved to <a href="{target}">{target}</a>.</p>', encoding="utf-8")

    base = site.get("url", "").rstrip("/")
    sitemap = "\n".join(f"  <url><loc>{base}{u}</loc></url>" for u in outputs if u.endswith("/"))
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sitemap}\n</urlset>\n')
    return outputs


# ── preview server ───────────────────────────────────────────────────────────

def snapshot():
    return {p: p.stat().st_mtime for d in (CONTENT, TEMPLATES, STATIC) for p in d.rglob("*") if p.is_file()}


def safe_build():
    try:
        out = build()
        print(f"[{time.strftime('%H:%M:%S')}] built {len(out)} pages into _site/")
        return True
    except ContentError as e:
        print(f"\n✗ BUILD FAILED\n  {e}\n")
        return False


def serve(port=8000):
    import functools
    import http.server

    safe_build()

    def watch():
        last = snapshot()
        while True:
            time.sleep(1)
            now = snapshot()
            if now != last:
                last = now
                safe_build()

    threading.Thread(target=watch, daemon=True).start()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print(f"Preview at http://localhost:{port}  (Ctrl+C to stop). Edits rebuild automatically; refresh the browser.")
        httpd.serve_forever()


if __name__ == "__main__":
    if "--serve" in sys.argv:
        serve(int(os.environ.get("PORT", 8000)))
    else:
        sys.exit(0 if safe_build() else 1)
