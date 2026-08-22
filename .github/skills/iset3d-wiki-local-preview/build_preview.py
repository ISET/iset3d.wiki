#!/usr/bin/env python3
"""Build (and optionally serve) a local HTML mirror of this wiki so it can
be browsed the way it will look on GitHub, before anything is committed.

Renders every *.md page with pandoc (GitHub-flavored markdown), wraps each
in the repository's _Sidebar.md, and rewrites GitHub-wiki-style bare links
(`[text](Page-Name)`, no extension) to point at the matching local .html
file. Links that don't resolve to a known page are left as-is but flagged
in the terminal output and highlighted red in the rendered page, which is
a good way to catch dead links before they reach GitHub.

Usage (run from anywhere; the wiki root is resolved relative to this file):
    python3 build_preview.py            # build once, print the output path
    python3 build_preview.py --serve    # build, then serve at a local URL
    python3 build_preview.py --serve --port 8743

Requires pandoc (https://pandoc.org, `brew install pandoc` /
`apt install pandoc`). Nothing is written inside the wiki checkout itself;
output goes to the system temp directory so it can never be committed by
accident.
"""
from __future__ import annotations

import argparse
import http.server
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# This file lives at <wiki-root>/.github/skills/wiki-local-preview/build_preview.py
WIKI_DIR = Path(__file__).resolve().parents[3]
OUT_DIR = Path(tempfile.gettempdir()) / f"{WIKI_DIR.name}-preview"

# Present in the repo but not real wiki content pages.
EXCLUDE = {"AGENTS.md", "CLAUDE.md", "GEMINI.md", "_Sidebar.md", "_Footer.md",
           "TODO-WIKI.md"}

CSS = """
body { max-width: 900px; margin: 0 auto; padding: 1.5rem 2rem 4rem;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  color: #1f2328; line-height: 1.6; display: flex; flex-direction: row-reverse;
  gap: 2.5rem; align-items: flex-start; }
nav { flex: 0 0 230px; position: sticky; top: 1.5rem; font-size: 0.9rem; }
nav ul { list-style: none; padding-left: 0.9rem; margin: 0.2rem 0; }
nav > ul { padding-left: 0; }
nav a { text-decoration: none; color: #0969da; }
nav a:hover { text-decoration: underline; }
main { flex: 1; min-width: 0; }
.missing-page { color: #cf222e; }
.banner { background: #fff8c5; border: 1px solid #d4a72c; border-radius: 6px;
  padding: 0.5rem 0.9rem; margin-bottom: 1.2rem; font-size: 0.85rem; }
h1,h2,h3 { border-bottom: 1px solid #d0d7de; padding-bottom: 0.3rem; }
code, pre { background: #f6f8fa; border-radius: 6px; }
pre { padding: 0.8rem; overflow-x: auto; }
code { padding: 0.15rem 0.35rem; }
pre code { padding: 0; background: none; }
img { max-width: 100%; }
table { border-collapse: collapse; }
td, th { border: 1px solid #d0d7de; padding: 0.4rem 0.7rem; }
"""

PAGE_TEMPLATE = """<!doctype html>
<html><head><meta charset="utf-8"><title>{title} - wiki preview</title>
<style>{css}</style></head><body>
<nav>{sidebar}</nav>
<main>
<div class="banner">Local preview of {repo}, uncommitted. Rebuild with build_preview.py after edits.</div>
{body}
</main>
</body></html>
"""


def md_to_html(md_path: Path) -> str:
    result = subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html", str(md_path)],
        capture_output=True, text=True, check=True,
    )
    return result.stdout


def rewrite_links(html: str, known_slugs: set) -> tuple[str, list]:
    """Point wiki-style bare links (no scheme, no extension) at the
    matching local .html file. Returns (new_html, unresolved_targets)."""
    unresolved = []

    def repl(m):
        href = m.group(1)
        if re.match(r"^([a-z]+:|#|\.\./|/)", href, re.I):
            return m.group(0)
        target = href.split("#", 1)[0]
        if "." in Path(target).name:
            return m.group(0)  # already has an extension (image, .md, etc.)
        # GitHub wiki treats spaces/underscores/hyphens as equivalent
        # page-name separators when resolving a link target.
        candidates = {target, target.replace(" ", "-"), target.replace("_", "-")}
        match = next((c for c in candidates if c in known_slugs), None)
        if match:
            frag = href[len(target):]
            return f'href="{match}.html{frag}"'
        unresolved.append(href)
        return m.group(0).replace('href="', 'class="missing-page" href="', 1)

    new_html = re.sub(r'href="([^"]+)"', repl, html)
    return new_html, unresolved


def build() -> None:
    if shutil.which("pandoc") is None:
        sys.exit(
            "pandoc is required and was not found on PATH.\n"
            "Install it with `brew install pandoc` (macOS), "
            "`apt install pandoc` (Debian/Ubuntu), or see https://pandoc.org."
        )

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True)

    # Copy non-markdown assets (images, etc.) as-is.
    for item in WIKI_DIR.iterdir():
        if item.name.startswith(".") or item.suffix == ".md":
            continue
        if item.is_dir():
            shutil.copytree(item, OUT_DIR / item.name)
        else:
            shutil.copy2(item, OUT_DIR / item.name)

    md_files = sorted(p for p in WIKI_DIR.glob("*.md") if p.name not in EXCLUDE)
    known_slugs = {p.stem for p in md_files}

    sidebar_md = WIKI_DIR / "_Sidebar.md"
    sidebar_html = md_to_html(sidebar_md) if sidebar_md.exists() else ""
    sidebar_html, sidebar_unresolved = rewrite_links(sidebar_html, known_slugs)

    all_unresolved = {}
    for md_path in md_files:
        body = md_to_html(md_path)
        body, unresolved = rewrite_links(body, known_slugs)
        if unresolved:
            all_unresolved[md_path.name] = unresolved
        page = PAGE_TEMPLATE.format(
            title=md_path.stem, css=CSS, sidebar=sidebar_html, body=body,
            repo=WIKI_DIR.name,
        )
        (OUT_DIR / f"{md_path.stem}.html").write_text(page)

    if (OUT_DIR / "Home.html").exists():
        (OUT_DIR / "index.html").write_text((OUT_DIR / "Home.html").read_text())

    print(f"Built {len(md_files)} pages into {OUT_DIR}")
    if sidebar_unresolved:
        print(f"_Sidebar.md: links with no matching page -> {sidebar_unresolved}")
    for name, links in all_unresolved.items():
        print(f"{name}: unresolved links -> {links}")


def serve(port: int) -> None:
    handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(
        *a, directory=str(OUT_DIR), **kw
    )
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        actual_port = httpd.server_address[1]
        print(f"Serving at http://127.0.0.1:{actual_port}/  (Ctrl-C to stop)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serve", action="store_true",
                         help="start a local HTTP server after building")
    parser.add_argument("--port", type=int, default=0,
                         help="port to serve on (default: pick a free port)")
    args = parser.parse_args()

    build()
    if args.serve:
        serve(args.port)
    else:
        print(f"Serve it with: python3 -m http.server -d {OUT_DIR} 8743")
