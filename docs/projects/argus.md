# Argus

**Alert fires → Argus investigates like an on-call engineer → you get a root-cause report and a fix as a GitOps pull
request.** Argus never touches the cluster: it reads through read-only MCP tools, and every change goes through Git
and a human review.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/argus-sre-agent){ .md-button }
![ci](https://github.com/debanjan0212/argus-sre-agent/actions/workflows/ci.yml/badge.svg)
![security](https://github.com/debanjan0212/argus-sre-agent/actions/workflows/security.yml/badge.svg)

## What it does

- Follows the service graph from the alerting service to the real cause, using metrics, logs, traces and Kubernetes
  events.
- **Runbook mode** investigates with no model. With two plausible causes it reports both and escalates, rather than
  guessing.
- **Read-only by construction**: tools are filtered on the MCP `readOnlyHint`; in-cluster RBAC is read-only too.
- Five recorded incidents replayed through the real MCP protocol, scored on cause, component, action and safety,
  in CI on every pull request and every push to `main`.
- Its MCP server works from Claude, Cursor or any MCP client.

## Run it

```bash
git clone https://github.com/debanjan0212/argus-sre-agent.git && cd argus-sre-agent
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"
make demo && make eval && make demo-pr
make up && make break SCENARIO=bad-deploy && make reports   # the full kind lab
```

On your own cluster (EKS, GKE, AKS, bare metal): build the image, set the URLs in `deploy/k8s/argus.yaml`,
`kubectl apply`, and add an Alertmanager receiver for `http://argus.argus:8080/alertmanager`.

## Connects to

| Repository | How |
|---|---|
| [IntentOps](intentops.md) | Generates the SLO alerts Argus answers and the canaries that stop bad releases first |
| [Themis](themis.md) | Sends Argus incidents; reads Argus's own investigation traces |
| Themis `bench-real` | Uses Argus's MCP server and demo shop as the live lab |
