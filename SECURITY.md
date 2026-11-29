# Security

## Report a problem

Use "Report a vulnerability" on this repository's Security tab. That opens a private report that only the maintainer can see. Please do not open a public issue for a security problem.

## What this repository is

A static site. MkDocs builds the pages in `docs/` and GitHub Pages serves them. There is no server code, no form, no sign-in and no analytics. As MkDocs Material does by default, the pages load their fonts from Google Fonts, and the diagrams load Mermaid from a CDN.

## What is enforced

- `.github/workflows/pages.yml` builds with `mkdocs build --strict`, so a link to a page that does not exist fails the build. It runs the scorecard script's self-test before the script itself.
- The scorecard script reads public data only, with the read-only token GitHub gives each job. No workflow uses a stored secret.
- Only the deploy job can publish. It alone has `pages: write` and `id-token: write`; every other job has read access.
- Every action is pinned to a full commit SHA, with the version in a comment.
- `.github/workflows/security.yml` calls the shared [aegis-pipelines](https://github.com/debanjan0212/aegis-pipelines) security workflow on every pull request, every push to `main` and once a week. That runs zizmor on the workflows, gitleaks over the full Git history, Trivy on `requirements.txt` and the config, and CodeQL on the Python and the workflows.
- Dependabot proposes package and action updates weekly, after a seven-day wait.
- `CODEOWNERS` sends every change to the owner.

## What is not covered yet

- `requirements.txt` pins `mkdocs-material` but not its dependencies, and has no hashes.
- No Content-Security-Policy. GitHub Pages does not let a site set response headers.
- Links to other sites, and to headings inside a page, are not checked.
