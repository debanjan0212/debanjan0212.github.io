# Engineering standards

The bar every active repository is held to. Not every repository meets it yet. The [scorecard](scorecard.md) checks
the measurable parts every day, and the supply-chain table below says where each practice is still missing.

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
2. **CI runs what you run.** Where a repository has a `Makefile`, `make check` on a laptop runs CI's lint and tests;
   the README says what CI runs on top (a live cluster, the sibling repositories). `ci` and `security` are green
   before a pull request is merged. The reviewer checks this; the ruleset does not require status checks yet.
3. **Owners review the risky paths.** Policy files, security code and pipelines are listed in `.github/CODEOWNERS`.
4. **Branches are named for what they hold**: `feature/`, `fix/`, `chore/`, `security/`, `docs/`.
   Every repository, the Aegis family included, has one long-lived branch, `main`: branches start from it and merge
   back into it by pull request, and releases are tags on `main`.
5. **Versions are semantic**, and each `CHANGELOG.md` records them. Tagged releases have started with
   aegis-pipelines `v0.1.0`; the other repositories' versions are not tagged yet.

## Supply chain

| Practice | Enforced by | Not yet in (29 November 2026) |
|---|---|---|
| Every GitHub Action is pinned to a full commit SHA, with the version in a comment | zizmor, in the repositories that call the shared security workflow (aegis-infra, aegis-deploy, aegis-web, aegis-pipelines and this site). Elsewhere the pins are kept by review | `ci.yml` in agent-harness-sdk, argus-sre-agent, intentops, observability and meridian uses version tags |
| Dependabot proposes dependency, Docker and Actions updates weekly | `.github/dependabot.yml` | meridian, observability, pythonscripts, Terraform_IaC |
| Python dependencies are installed from hashed lock files | `requirements.lock`, audited by pip-audit | agent-harness-sdk, argus-sre-agent and intentops run pip-audit without a hashed lock file; observability and pythonscripts have neither; this site pins its one package without a hash |
| No secret ever in Git; the whole history is scanned | gitleaks | meridian scans only the new commits; portfolio-website, observability, pythonscripts and Terraform_IaC have no secret scan |
| Dependencies, Dockerfiles, Kubernetes and IaC are scanned for fixable high and critical findings | Trivy | meridian, observability, pythonscripts, Terraform_IaC |
| Code is scanned | Bandit, CodeQL | meridian, observability, pythonscripts, Terraform_IaC |
| No long-lived cloud or model keys in CI | Workload identity federation (OIDC), as in Themis `bench-real` | none: no workflow reads a stored secret |

The five `aegis-*` repositories that hold only a README have no workflows yet, so they are not in this table.

The shared versions of these checks live in [aegis-pipelines](projects/aegis-pipelines.md).

## Design rules for the agent tools

1. **Offline first.** It runs with no cloud and no API key; a model and a cloud are settings, never code.
2. **Risky actions wait for a human.** Policy, not the model, decides which ones; in Aegis the approval is tied to the exact plan.
3. **Agents choose from an allow-list**; the guard that checks them is code, not a model.
4. **Telemetry and logs are untrusted input.**
5. **Everything is recorded.** Argus, the SDK and Themis trace each step with OpenTelemetry (Aegis does on
   `develop`), and Aegis keeps a hash-chained audit log.
6. **A component is added only when its trigger is met.** Each one costs something to run, to secure and to explain.
