# aegis-pipelines

**The CI and security checks, written once.** A repository calls these reusable workflows instead of keeping its own
copy, so a scanner version or a rule changes in one place. The newer repositories call them; the older ones still
keep their own copies.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/aegis-pipelines){ .md-button }
![selftest](https://github.com/debanjan0212/aegis-pipelines/actions/workflows/selftest.yml/badge.svg)

| Job | Tool | Fails when |
|---|---|---|
| Workflow security | zizmor | An action is not pinned to a commit, untrusted text reaches a script, or a job has wider permissions than it needs |
| Secret scan | gitleaks | A secret is anywhere in the Git history |
| Trivy | Trivy | A fixable high or critical finding in dependencies, Dockerfile, Kubernetes or IaC |
| Python | Bandit, pip-audit | A medium or worse finding, or a known vulnerable dependency |
| Static analysis | CodeQL | Results go to the Security tab |

## Use it

```yaml
jobs:
  security:
    permissions: {contents: read, security-events: write}
    uses: debanjan0212/aegis-pipelines/.github/workflows/security.yml@<FULL_COMMIT_SHA> # v0.1.0
```

Always pin by full commit SHA with the version in a comment; Dependabot proposes updates.

## Status

Released as `v0.1.0`. [aegis-infra](aegis-infra.md), [aegis-deploy](aegis-deploy.md) and [aegis-web](aegis-web.md)
call the shared security workflow, and aegis-deploy also calls the Python CI. The older repositories still have their own copies of `ci.yml` and
`security.yml`; moving them over is on the [roadmap](../roadmap.md).
