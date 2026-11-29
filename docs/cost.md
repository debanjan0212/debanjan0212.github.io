# Cost

**Evaluating the agent tools costs $0.** They run offline on a laptop, and the full Kubernetes labs run in kind.
Money is spent only when you choose a hosted model or a cloud cluster, or run one of the three projects built for a
cloud: Terraform_IaC and pythonscripts (AWS) and Meridian (Netlify and Supabase).

Every figure below is taken from the repository named next to it. Figures marked *extrapolated* are arithmetic on a
measured number; nothing else is a guess.

## At a glance

| What you run | Monthly cost | Source |
|---|---|---|
| Every demo, test and offline mode | **$0** | each README, *Start here* |
| The kind labs (Argus, IntentOps, Themis `bench-real`) | **$0** on a laptop or on GitHub Actions for a public repository | Argus and IntentOps READMEs; Themis `bench-real.yml` |
| This site | **$0**: GitHub Pages and Actions on a public repository | this repository |
| An Aegis cluster on your laptop, with Argo CD, Keycloak and the console | **$0** | [aegis-infra](projects/aegis-infra.md), [aegis-deploy](projects/aegis-deploy.md), [aegis-web](projects/aegis-web.md) |
| An Aegis cluster on AKS, GKE or EKS | charged from the minute it exists until `make destroy`; no measured figure yet | aegis-infra `docs/` |
| A model through Ollama on your machine | **$0** | Argus, IntentOps, agent-harness-sdk READMEs |
| An incident investigated by Claude Haiku | **about $0.0037** each: 5 model calls, about 23,000 tokens | [Themis RESULTS-real.md](https://github.com/debanjan0212/themis-agent-sre/blob/main/docs/RESULTS-real.md) |
| 1,000 such incidents a month | **about $3.70** *(extrapolated)* | the line above × 1,000 |
| A small always-on AWS EKS dev cluster to host the tools | **about $160–220+**, more at the code's default node counts | [Terraform_IaC README](https://github.com/debanjan0212/Terraform_IaC#cost) |

## Hosted models

Measured on a live kind cluster with a real fault, on 26 November 2026:

| Run | Model calls | Tokens in / out | Cost |
|---|---|---|---|
| 1 | 5 | 22,655 total | $0.0036 |
| 2 | 5 | 20,653 / 3,246 | $0.0037 |

Each run: seven read-only tool calls, one revert, the shop healthy 80–101 seconds after the page.
Two runs of one fault are a start, not a benchmark.

To keep model spend bounded in your own runs:

- agent-harness-sdk enforces a step, tool-call, token and time budget on every run.
- Themis can turn on a per-task cost indicator (`cost_ceiling` in its configuration); an agent that keeps
  overspending loses autonomy like any other SLO breach.
- Every tool falls back to its offline rules, so a model outage or an exhausted balance never stops an incident.

## Running in a cloud

### One small Kubernetes cluster (AWS, ap-southeast-1)

From the [Terraform_IaC](projects/terraform-iac.md) baseline:

| Item | Monthly |
|---|---|
| EKS control plane | about $74 |
| 2 × t3.medium nodes | about $60–70 |
| EBS volumes | about $5–10 |
| Load balancer | about $20–30, plus usage |
| CloudWatch logs and metrics | about $5–15 |
| **Total** | **about $160–220+** |

Those figures assume 2 × t3.medium. As written, the code's defaults run 3 × t3.medium in AWS_Basic and
13 × m5.xlarge in AWS_HELM, plus a NAT gateway the list leaves out, so expect more, and much more for AWS_HELM.

For sizing: the Argus lab asks Docker for about 8 GB of memory, and AWS_Basic's 3 × t3.medium is 12 GB in total.
Themis's team mode adds a Postgres database, priced by your provider.

### One production service, priced on every cloud

`intentops compare` on the example `payments-api` (400 requests a second at peak, 99.95% SLO, 4–12 replicas):

| Cloud | At minimum scale | At peak scale |
|---|---|---|
| AWS | $65.55 | $196.66 |
| Azure | $64.97 | $194.91 |
| GCP | $72.12 | $216.37 |
| kind | $0.00 | $0.00 |

This is the compute for that one service, from the price profiles in IntentOps. Run it on your own intent file to
price your service: `intentops compare <your-file>.yaml`.

### An agentic application with full telemetry

The planning ranges from the
[observability cost model](https://github.com/debanjan0212/observability/blob/main/docs/COST-MODEL.md):

| Scenario | Planning range |
|---|---|
| Local development | $0, plus your machine |
| Small proof of concept | $25–150 a month, plus model usage |
| Production, small | $150–800 a month, plus model and observability backend |
| Production, growing | $800+ a month; needs a capacity model |

The largest variables are usually model tokens and telemetry ingestion and retention, not the containers.

## The web apps

| App | Runs on | Cost notes |
|---|---|---|
| [portfolio-website](projects/portfolio.md) | Netlify | Its assistant runs on a model free tier |
| [meridian](projects/meridian.md) | Netlify Functions, Supabase, Gemini free tier | Paid travel APIs are called only by signed-in users, rate limited and cached. Payments stay `off` until the go-live checklist in its README is done |

!!! note "These are budgets, not quotes"
    Cloud prices change. Check the provider's calculator before you commit, and set a budget alert before you turn
    on a paid model or a hosted observability backend.
