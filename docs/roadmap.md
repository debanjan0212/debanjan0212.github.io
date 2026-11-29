# Roadmap

## The Aegis platform split

Today `aegis-war-room` holds the agents, the defences and the incident flow. Four more repositories have code:
`aegis-pipelines`, `aegis-infra`, `aegis-deploy` and `aegis-web`. The other five hold only a README that says when
each one starts. The plan in war-room's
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
| `aegis-contracts` | The shapes agents exchange, and the model toggle | agents move out of the core repository | :material-progress-clock: Not started; README says when |
| `aegis-agents` | The agents, grouped by squad | a second team writes agents | :material-progress-clock: Not started; README says when |
| `aegis-connectors` | One MCP server per outside system, read and write separate | the third connector is written | :material-progress-clock: Not started; README says when |
| `aegis-guard` | Policy engine, Code Guard, Patch, Red Team, compliance evidence | a second product wants the same guard | :material-progress-clock: Not started; README says when |
| `aegis-evals` | Recorded incidents and scoring; blocks a release that scores worse | the second cloud model is in real use | :material-progress-clock: Not started; README says when |

The phases from war-room's ROADMAP. On 29 November 2026 Aegis sits between phase 0 and phase 1. It has 10 agents
and five repositories with code. `aegis-web` and `aegis-deploy`, planned for phase 1, run on a laptop, but there is
no hosted demo yet. `aegis-pipelines` and `aegis-infra` exist ahead of their phase.

| Phase | When | Repositories | Agents |
|---|---|---|---|
| 0 · Hackathon | the start | 1 | 10 |
| 1 · First hosted demo | a client can open it in a browser | 3: add `aegis-web`, `aegis-deploy` | 15 |
| 2 · Platform | agents run as separate services | 8: add contracts, agents, connectors, guard, pipelines | 18 |
| 3 · Product | a paying client | 9, plus a private config repository per client | 22 |

## Next across the portfolio

| Item | Repository |
|---|---|
| Release `develop` to `main` (25 commits ahead on 29 November 2026, including OpenTelemetry) | aegis-war-room |
| Move the older repositories' `ci.yml` and `security.yml` onto the shared workflows (`v0.1.0`) | aegis-pipelines |
| Three runs of each of five faults on the live cluster, beyond the first two runs of one | themis-agent-sre |
| Single sign-on with viewer, approver and admin roles; Postgres for incidents | aegis-war-room |
| Publish to PyPI | agent-harness-sdk |
| Cost from live usage (OpenCost) next to the estimate | intentops |
