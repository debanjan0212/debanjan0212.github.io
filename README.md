# debanjan0212.github.io

The map of my repositories: how they connect, how to run each one, and what it costs.

**Live: https://debanjan0212.github.io**

Built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) and published by
`.github/workflows/pages.yml` on every push to `main` and once a day. The daily run regenerates
`docs/scorecard.md` from the GitHub API with `scripts/scorecard.py`, so the scorecard never goes stale. A pull
request runs the same build without publishing.

## Work on it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
GH_TOKEN=$(gh auth token) python scripts/scorecard.py   # optional: refresh the scorecard
mkdocs serve                                            # http://127.0.0.1:8000, reloads on save
mkdocs build --strict                                   # what CI runs
```

## Where things are

| Path | What |
|---|---|
| `docs/index.md` | Home: the system at a glance and the catalogue |
| `docs/architecture.md` | How the repositories connect |
| `docs/run-it.md` | Quick starts, the whole system on one laptop, the labs |
| `docs/cost.md` | What it costs, every figure linked to its source |
| `docs/projects/` | One page per repository, same shape for each |
| `docs/standards.md` | The bar every repository is held to |
| `docs/scorecard.md` | Generated. Do not edit by hand |
| `docs/roadmap.md` | What comes next |
| `docs/assets/` | The favicon and the link-preview image (`og.png`, 1200 × 630) |
| `docs/robots.txt` | Lets search engines in and points them at the sitemap |
| `overrides/main.html` | Adds the link-preview tags to every page |
| `SECURITY.md` | How to report a problem, and what is and is not checked |

A new repository gets a page in `docs/projects/`, a line in `mkdocs.yml` under `nav`, and a row in the catalogue on
`docs/index.md`. Each repository's README stays the source of truth; these pages link into it.

MIT licence.
