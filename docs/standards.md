# Engineering standards

The bar every active repository is held to. The [scorecard](scorecard.md) checks the measurable parts every day.

## The front door

| Every repository has | Why |
|---|---|
| A one-line **description** and **topics** | It is what GitHub search, the profile page and link previews show |
| A README that starts with **Start here**: a *What you need* table, then numbered steps that stop at what you need | Anyone can run it in minutes, without reading the code |
| A **What is not done yet** section | Being straight about the edges is cheaper than being caught out |
| `SECURITY.md`: how to report a problem, what is covered and what is not | Researchers know where to go |
| `CONTRIBUTING.md` and `CHANGELOG.md` | How a change gets in, and what changed in each release |
| An MIT licence | Without a licence, nobody may legally use the code |

## Changes

1. **Nobody pushes straight to the default branch.** Every change is a pull request. A daily job applies a ruleset
   to every public repository: a pull request with one approval, no force pushes, no deletion of the default branch. The owner can bypass it in an emergency.
2. **CI runs what you run.** `make check` on a laptop is the same as CI. `ci` and `security` must be green to merge.
3. **Owners review the risky paths.** Policy files, security code and pipelines are listed in `.github/CODEOWNERS`.
4. **Branches are named for what they hold**: `feature/`, `fix/`, `chore/`, `security/`, `docs/`.
   The Aegis family adds Gitflow: `develop` is the next release, `release/` and `hotfix/` branches go to `main`.
5. **Versions are semantic**, and `main` holds released code.

## Supply chain

| Practice | Enforced by |
|---|---|
| Every GitHub Action is pinned to a full commit SHA, with the version in a comment | zizmor in the security workflow |
| Dependabot proposes dependency, Docker and Actions updates weekly | `.github/dependabot.yml` |
| Python dependencies are installed from hashed lock files | `requirements.lock`, audited by pip-audit |
| No secret ever in Git; the whole history is scanned | gitleaks |
| Dependencies, Dockerfiles, Kubernetes and IaC are scanned for fixable high and critical findings | Trivy |
| Code is scanned | Bandit, CodeQL |
| No long-lived cloud or model keys in CI | Workload identity federation (OIDC), as in Themis `bench-real` |

The shared versions of these checks live in [aegis-pipelines](projects/aegis-pipelines.md).

## Design rules for every tool

1. **Offline first.** It runs with no cloud and no API key; a model and a cloud are settings, never code.
2. **A human approves every change**, and the approval is tied to the exact plan.
3. **Agents choose from an allow-list**; the guard that checks them is code, not a model.
4. **Telemetry and logs are untrusted input.**
5. **Everything is traced** with OpenTelemetry and recorded in an audit log.
6. **A component is added only when its trigger is met.** Each one costs something to run, to secure and to explain.
