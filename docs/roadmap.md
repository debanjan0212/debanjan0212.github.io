# Roadmap

## The Aegis platform split

Today `aegis-war-room` holds the first agents, the defences and the incident flow, and twelve more repositories have
code of their own. Only `aegis-evals` is still a README that says when it starts. The plan in war-room's
[ROADMAP](https://github.com/debanjan0212/aegis-war-room/blob/main/docs/ROADMAP.md) and
[BLUEPRINT](https://github.com/debanjan0212/aegis-war-room/blob/main/docs/BLUEPRINT.md) grows the family to nine
repositories, plus `aegis-infra`, which came later, and to about 22 agents in seven squads. **Each one is added only
when its trigger is met**.

| Repository | What will live there | Added when | Today |
|---|---|---|---|
| `aegis-war-room` | The orchestrator: incident flow, go / no-go, API, audit log | exists | :material-check-circle:{ .green } Active |
| `aegis-pipelines` | Shared CI and security workflows | the third repository exists | :material-check-circle:{ .green } Active |
| [`aegis-infra`](projects/aegis-infra.md) | The cluster and Argo CD, on kind, bare metal, AKS, GKE or EKS | the first shared cluster | :material-check-circle:{ .green } Active: kind proven, clouds tested but not yet applied |
| [`aegis-web`](projects/aegis-web.md) | The console: sign-in, then the screens for each product | a second front end appears | :material-check-circle:{ .green } Active: sign-in, Overview and People |
| [`aegis-deploy`](projects/aegis-deploy.md) | What runs where, installed by Argo CD | the first shared cluster | :material-check-circle:{ .green } Active: Keycloak sign-in |
| [`aegis-contracts`](https://github.com/debanjan0212/aegis-contracts) | The shapes services send each other, and the one sign-in check | agents move out of the core repository | :material-check-circle:{ .green } Active: Python package, JSON Schema and TypeScript |
| [`aegis-agents`](https://github.com/debanjan0212/aegis-agents) | The agents, grouped by squad | a second team writes agents | :material-check-circle:{ .green } Active: one agent, Ask, which waits for an admin's go before any change |
| [`aegis-connectors`](https://github.com/debanjan0212/aegis-connectors) | The tools agents ask for, each marked read or write and checked again before it runs | the third connector is written | :material-check-circle:{ .green } Active: Kubernetes tools |
| [`aegis-guard`](https://github.com/debanjan0212/aegis-guard) | Everything that says no: allow, ask a person, or refuse each tool call | a second product wants the same guard | :material-check-circle:{ .green } Active: policy and approval checks |
| [`clio-flight-recorder`](https://github.com/debanjan0212/clio-flight-recorder) | Every step of every run, in order and hash-chained, so a run can be replayed and an edit shows | not in the original plan | :material-check-circle:{ .green } Active |
| [`iris-model-router`](https://github.com/debanjan0212/iris-model-router) | One OpenAI-compatible door to every model: local, Azure, AWS or Google, picked by `id` | not in the original plan | :material-check-circle:{ .green } Active |
| [`janus-change-risk`](https://github.com/debanjan0212/janus-change-risk) | How risky a change is: a level, a score and each reason, shown to the person who approves it | not in the original plan | :material-check-circle:{ .green } Active: used by `aegis-agents` |
| [`atlas-paved-road`](https://github.com/debanjan0212/atlas-paved-road) | One command that starts a new service with the family's checks already in it | not in the original plan | :material-check-circle:{ .green } Active |
| `aegis-evals` | Recorded incidents and scoring; blocks a release that scores worse | the second cloud model is in real use | :material-progress-clock: Not started; README says when |

The phases from war-room's ROADMAP. On 22 December 2026 Aegis sits between phase 0 and phase 1. Thirteen repositories have code;
`aegis-evals` is the one still waiting for its trigger. Everything runs on a laptop, and there is no hosted demo yet.

| Phase | When | Repositories | Agents |
|---|---|---|---|
| 0 · Hackathon | the start | 1 | 10 |
| 1 · First hosted demo | a client can open it in a browser | 3: add `aegis-web`, `aegis-deploy` | 15 |
| 2 · Platform | agents run as separate services | 8: add contracts, agents, connectors, guard, pipelines | 18 |
| 3 · Product | a paying client | 9, plus a private config repository per client | 22 |

## Next across the portfolio

| Item | Repository |
|---|---|
| Move the older repositories' `ci.yml` and `security.yml` onto the shared workflows (`v0.1.0`) | aegis-pipelines |
| Three runs of each of five faults on the live cluster, beyond the first two runs of one | themis-agent-sre |
| Single sign-on with viewer, approver and admin roles; Postgres for incidents | aegis-war-room |
| Publish to PyPI | agent-harness-sdk |
| Cost from live usage (OpenCost) next to the estimate | intentops |
