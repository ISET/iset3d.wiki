---
name: wiki-local-preview
description: Preview iset3d.wiki locally in a browser before pushing — rendered HTML with the sidebar and inter-page links resolved, the same way it will look on GitHub. Use when the user wants to "see how this looks," "preview the wiki," "check links before committing," or asks how to view the wiki without pushing to GitHub first.
---

# Local wiki preview

GitHub Wiki repositories are raw markdown; GitHub renders them
server-side, so there is no HTML or index file checked into the repo.
`build_preview.py` (in this skill's directory) builds one locally: it
renders every `*.md` page with pandoc, wraps each page in the current
`_Sidebar.md`, and rewrites GitHub-wiki-style bare links
(`[text](Page-Name)`, no `.md` extension) to the matching local `.html`
file so cross-page navigation works the same as on the real site.

## When to use this

The user wants to see rendered changes before pushing to GitHub, wants to
sanity-check that a reorganization's links still resolve, or asks how to
view the wiki "as it would appear on the site" from a local checkout.

## Running it

Requires `pandoc` on `PATH` (`brew install pandoc` / `apt install
pandoc`). The script resolves the wiki root relative to its own location,
so it works from any checkout without editing paths.

```bash
python3 .github/skills/wiki-local-preview/build_preview.py --serve
```

This builds the site into a system temp directory (never inside the wiki
checkout, so generated HTML can't accidentally get committed or pushed)
and starts a local server, printing a `http://127.0.0.1:<port>/` URL.
Run it in the background if the agent's tool supports that, since it
blocks serving until stopped.

To just build without serving (e.g., to hand the output path to another
tool, or because a server is already running from a previous build):

```bash
python3 .github/skills/wiki-local-preview/build_preview.py
```

Re-run after any edit to `.md` files in the wiki and refresh the browser
— there is no watch mode.

## Reading the output

The build prints any links it could not resolve to a known page, e.g.:

```
Installation.md: unresolved links -> ['Docker-GPU']
```

That means `Installation.md` links to a `Docker-GPU` page that doesn't
exist anywhere in the wiki — a real dead link, not a preview artifact.
The same links are highlighted in red (`class="missing-page"`) in the
rendered HTML, so broken navigation is visible while clicking through the
site, not just in the build log. Treat both as signal to fix, not to
ignore as a limitation of the preview tool.

## Limitations

- Renders GitHub-flavored markdown reasonably closely but is not
  pixel-identical to GitHub's own CSS.
- Only resolves links to other pages in this same wiki repo; links into
  the main `ISET3d` code repository or external URLs are left untouched.
- No live-reload; the loop is edit → re-run the script → refresh the tab.
