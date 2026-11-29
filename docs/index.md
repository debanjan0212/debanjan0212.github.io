---
hide: [navigation]
---

# Reliability engineering for AI agents

I build open-source tools that let AI agents do on-call work safely: investigating incidents, proposing a fix, and
acting only after a human says go. There is also the control plane that holds those agents to an error budget, the
way we hold services to one.

This site is the map. Each repository's README is the source of truth for that repository. These pages show how the
repositories fit together, how to run each one, and what it costs.

<div class="grid cards" markdown>

-   :material-sitemap: **[Architecture](architecture.md)**

    How the repositories connect: which one emits telemetry, which one governs, which one responds.

-   :material-play-circle: **[Run it](run-it.md)**

    Every agent tool runs offline in two to five minutes, with no cloud account and no API key. Three projects are
    built for a cloud and need an account: Terraform_IaC and pythonscripts (AWS) and Meridian (Netlify and Supabase).
    Start here.

-   :material-currency-usd: **[Cost](cost.md)**

    $0 to evaluate the agent tools. The real numbers for running it in a cloud, each one taken from its repository.

-   :material-shield-check: **[Standards](standards.md)**

    Branching, protection, pinned CI and scanning: the bar every repository is held to, where each one falls short,
    and the live [scorecard](scorecard.md).

</div>

## The system at a glance

```mermaid
flowchart LR
    SDK["agent-harness-sdk<br/><small>build agents</small>"]
    TH["Themis<br/><small>govern agents</small>"]
    AWR["Aegis War Room<br/><small>agents + human go/no-go</small>"]
    AR["Argus<br/><small>alert → RCA → GitOps PR</small>"]
    IO["IntentOps<br/><small>intent → manifests, SLOs, cost</small>"]

    SDK -- "OpenTelemetry spans" --> TH
    TH -- "gate: allow / approve / stop" --> SDK
    TH -- "incidents (Alertmanager webhook)" --> AWR
    TH -- "incidents (Alertmanager webhook)" --> AR
    AWR -. "its agents' spans" .-> TH
    AR -. "its investigations' spans" .-> TH
    IO -- "renders Themis's deployment" --> TH
    IO -- "SLO alerts + canary gates" --> AR
```

**Three of the tools make agents do SRE work** (Aegis, Argus, and agent-harness-sdk's Incident Commander).
**Themis does SRE work on the agents.** IntentOps turns a one-file description of a service into what it needs to run.
Themis's `make ecosystem` target clones the other four at pinned commits and tests each connection end to end, with
nothing mocked.

## Catalogue

| Repository | What it is | Status |
|---|---|---|
| [themis-agent-sre](projects/themis.md) | Error budgets, chaos and root cause for fleets of AI agents | :material-check-circle:{ .green } Active |
| [aegis-war-room](projects/aegis-war-room.md) | Ten agents investigate an alert out loud; a human says go or no-go | :material-check-circle:{ .green } Active |
| [argus-sre-agent](projects/argus.md) | Alert to root cause to a fix as a GitOps pull request, over read-only MCP tools | :material-check-circle:{ .green } Active |
| [agent-harness-sdk](projects/agent-harness-sdk.md) | Base SDK for production agents: read, analyse, decide, act, with OpenTelemetry built in | :material-check-circle:{ .green } Active |
| [intentops](projects/intentops.md) | Describe a service once; get capacity, SLO alerts, canaries, cost and manifests for any cloud | :material-check-circle:{ .green } Active |
| [aegis-pipelines](projects/aegis-pipelines.md) | Reusable CI and security workflows, written once and called by each repository | :material-check-circle:{ .green } Active |
| [observability](projects/observability.md) | Reference agentic app with full OpenTelemetry: traces, metrics, logs, browser RUM | :material-book-open-variant: Reference |
| [Terraform_IaC](projects/terraform-iac.md) | Two AWS EKS baselines in Terraform, with a cost breakdown | :material-book-open-variant: Reference |
| [meridian](projects/meridian.md) | AI trip planner: Vite + React on Netlify Functions, Supabase login | :material-check-circle:{ .green } Active |
| [portfolio-website](projects/portfolio.md) | [debanjansre.online](https://debanjansre.online): replays real runs of the tools above | :material-check-circle:{ .green } Active |
| [pythonscripts](projects/utilities.md) | S3 bucket analyser with Excel and PDF cost reports | :material-wrench: Utility |
| [aegis-infra](projects/aegis-infra.md) | One cluster contract, five targets (kind, bare metal, AKS, GKE, EKS), Argo CD on top | :material-check-circle:{ .green } Active |
| [aegis-deploy](projects/aegis-deploy.md) | What runs on the Aegis clusters; first piece: Keycloak sign-in | :material-check-circle:{ .green } Active |
| [aegis-web](projects/aegis-web.md) | The Aegis console: sign in through Keycloak, invite people, set who can change things | :material-check-circle:{ .green } Active |
| Aegis services: [aegis-contracts](https://github.com/debanjan0212/aegis-contracts), [aegis-agents](https://github.com/debanjan0212/aegis-agents), [aegis-connectors](https://github.com/debanjan0212/aegis-connectors), [aegis-guard](https://github.com/debanjan0212/aegis-guard), [clio-flight-recorder](https://github.com/debanjan0212/clio-flight-recorder), [iris-model-router](https://github.com/debanjan0212/iris-model-router) | The war room split into services: shared shapes and sign-in, the agents, their tools, the guard, the run recorder and the model router | :material-check-circle:{ .green } Active; see the [roadmap](roadmap.md) |
| `aegis-evals` | Recorded incidents and scoring that block a release that scores worse | :material-progress-clock: [Planned](roadmap.md) |

Every public repository is also checked automatically, every day, on the [scorecard](scorecard.md).
