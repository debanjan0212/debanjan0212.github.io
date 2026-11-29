# IntentOps

**Describe a service once, run it on any cloud.** Write what you want (SLO, traffic, budget, data sensitivity).
IntentOps plans capacity, writes the SLO alerts and canary gates, prices it on every cloud, checks it against policy,
and renders plain Kubernetes manifests for EKS, GKE, AKS, bare metal or kind.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/intentops){ .md-button }
![ci](https://github.com/debanjan0212/intentops/actions/workflows/ci.yml/badge.svg)
![security](https://github.com/debanjan0212/intentops/actions/workflows/security.yml/badge.svg)

## What it does

- **Planner**: replicas from peak traffic at 70% utilisation, an HA floor from the SLO, error budget, multi-window
  burn-rate alerts.
- **Policy gate**: pinned images, HA for 99.9%+, PodDisruptionBudget, cost within budget, non-root, and more.
- **Renderer**: plain manifests, Helm charts or Kustomize, per cloud.
- **Canary judge**: 10% → 50% → 100%, rolled back automatically on an SLO breach (Argo Rollouts).
- An AI model may draft the intent from a sentence. It never writes YAML: a deterministic compiler does.

## Run it

```bash
git clone https://github.com/debanjan0212/intentops.git && cd intentops
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"
intentops plan examples/payments-api.yaml
intentops compare examples/payments-api.yaml
make up && make release-bad        # the full lab: a bad canary is rolled back
```

## Connects to

| Repository | How |
|---|---|
| [Themis](themis.md) | Renders Themis's production deployment from `deploy/intent.yaml` |
| [Argus](argus.md) | Writes the alerts Argus answers and the canaries that catch bad releases before Argus is paged |
