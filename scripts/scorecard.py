"""Write docs/scorecard.md: every public repository of the account, checked against the standards page.

Runs in the Pages workflow every day, so the table is never older than a day.
    python scripts/scorecard.py               # needs GITHUB_TOKEN or GH_TOKEN (any token; public data only)
    python scripts/scorecard.py --selftest    # checks the rules on a fixture, no network
"""

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

OWNER = "debanjan0212"
OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "scorecard.md")
STUB_BYTES = 300  # a README smaller than this is a title, not documentation

# (column, test on repo metadata and the set of file paths on the default branch)
CHECKS = [
    ("Description", lambda r, f: bool((r.get("description") or "").strip())),
    ("Topics", lambda r, f: bool(r.get("topics"))),
    ("Licence", lambda r, f: r.get("license") is not None),
    ("README", lambda r, f: f.get("README.md", 0) >= STUB_BYTES),
    ("CI", lambda r, f: any(p.startswith(".github/workflows/") for p in f)),
    ("Security scan", lambda r, f: any(p.startswith(".github/workflows/") and "security" in p for p in f)),
    ("Dependabot", lambda r, f: ".github/dependabot.yml" in f),
    ("CODEOWNERS", lambda r, f: bool({".github/CODEOWNERS", "CODEOWNERS", "docs/CODEOWNERS"} & f.keys())),
    ("SECURITY.md", lambda r, f: "SECURITY.md" in f),
]


def get(path):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    req = urllib.request.Request(f"https://api.github.com{path}", headers={"Accept": "application/vnd.github+json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def files(repo):
    """Path -> size for every file on the default branch; empty for a repository with no commits."""
    try:
        tree = get(f"/repos/{OWNER}/{repo['name']}/git/trees/{repo['default_branch']}?recursive=1")
    except urllib.error.HTTPError as e:
        if e.code in (404, 409):  # 409: empty repository
            return {}
        raise
    return {t["path"]: t.get("size", 0) for t in tree.get("tree", []) if t["type"] == "blob"}


def score(repo, fileset):
    return [check(repo, fileset) for _, check in CHECKS]


def render(rows):
    now = datetime.now(timezone.utc).strftime("%d %B %Y, %H:%M UTC")
    head = ["Repository", *[c for c, _ in CHECKS], "Score", "Last push"]
    lines = [
        "# Repository scorecard",
        "",
        f"Every public repository, checked against the [standards](standards.md). Generated {now} by",
        "[`scripts/scorecard.py`](https://github.com/debanjan0212/debanjan0212.github.io/blob/main/scripts/scorecard.py)",
        "from the GitHub API; the Pages workflow regenerates it every day.",
        "",
        f"A README under {STUB_BYTES} bytes counts as missing: a title alone is not documentation.",
        "",
        "| " + " | ".join(head) + " |",
        "|" + "---|" * len(head),
    ]
    for name, url, results, pushed in sorted(rows, key=lambda r: (-sum(r[2]), r[0].lower())):
        marks = [":material-check:{ .green }" if ok else ":material-close:{ .red }" for ok in results]
        lines.append(f"| [{name}]({url}) | " + " | ".join(marks) + f" | {sum(results)}/{len(results)} | {pushed} |")
    return "\n".join(lines) + "\n"


def main():
    repos = get(f"/users/{OWNER}/repos?per_page=100&type=owner")
    rows = []
    for repo in repos:
        if repo["private"] or repo["fork"] or repo["archived"]:
            continue
        rows.append((repo["name"], repo["html_url"], score(repo, files(repo)), repo["pushed_at"][:10]))
    with open(OUT, "w") as fh:
        fh.write(render(rows))
    print(f"scorecard: {len(rows)} repositories -> {os.path.normpath(OUT)}")


def selftest():
    full = {"description": "x", "topics": ["sre"], "license": {"spdx_id": "MIT"}}
    good = {"README.md": 5000, ".github/workflows/ci.yml": 1, ".github/workflows/security.yml": 1,
            ".github/dependabot.yml": 1, ".github/CODEOWNERS": 1, "SECURITY.md": 1}
    assert all(score(full, good)), score(full, good)
    stub = score({"description": "", "topics": [], "license": None}, {"README.md": 20})
    assert not any(stub), stub
    assert "1/9" not in render([("r", "u", stub, "2026-01-01")]) and "0/9" in render([("r", "u", stub, "2026-01-01")])
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
