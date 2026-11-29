# Aegis War Room

**An alert fires → a team of AI agents investigates out loud → a defender checks their fix → you say go or no-go →
only then is anything changed.** A voice assistant briefs you and takes "go" and "no-go" by voice.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/aegis-war-room){ .md-button }
![ci](https://github.com/debanjan0212/aegis-war-room/actions/workflows/ci.yml/badge.svg)
![security](https://github.com/debanjan0212/aegis-war-room/actions/workflows/security.yml/badge.svg)

## How an incident flows

```mermaid
flowchart LR
    A[Alert] --> T[Triage] --> S[Signals] & C[Changes] --> R[Runbook] --> P[Planner] --> D{Defender}
    D -- blocked --> P
    D -- allowed --> H{You: go / no-go}
    H -- go --> E[Executor] --> V[Verifier] --> W[Scribe]
    H -- no-go --> W
```

| Agent | Its one job |
|---|---|
| Triage | How bad is it, and which service is hurt? |
| Signals | Metrics, logs and traces; quarantines log lines aimed at the AI |
| Changes | What changed just before? |
| Runbook | Which written procedure fits? |
| Planner | The root cause and **one** action from an allowed list |
| Defender | Fixed rules, no model, so it cannot be talked round |
| Executor | Runs the approved action and nothing else |
| Verifier | "Applied" is not "worked": checks the numbers again |
| Scribe | Postmortem draft and the team update |
| Code Guard | Scans the repository for vulnerabilities |

## Run it

```bash
git clone https://github.com/debanjan0212/aegis-war-room.git && cd aegis-war-room
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"
aegis demo                 # the payment incident; type go or no-go
aegis drill                # eight attacks on the defences
cd web && npm ci && cd .. && make serve    # the screen on http://localhost:8000
```

Models: **Offline rules** by default; Azure OpenAI, AWS Bedrock and Google Vertex are a dropdown in
`config/models.yaml`. Real system: point it at the [OpenTelemetry Demo](https://opentelemetry.io/docs/demo/) with
`AEGIS_SOURCE=otel-demo`. Alerts arrive at `POST /api/alerts` in Alertmanager and Grafana format.

## Connects to

| Repository | How |
|---|---|
| [Themis](themis.md) | Receives Themis incidents; reports its own agents to Themis (on `develop`) |
| [aegis-pipelines](aegis-pipelines.md) | The shared CI and security workflows written for the Aegis family |
| `aegis-*` | The planned split of this repository; see the [roadmap](../roadmap.md) |

## Not done yet

- Cloud models are wired but not yet proven with a real call.
- No login: it listens on your machine only. Do not put it on the public internet.
- Incidents live in memory; the audit log on disk survives a restart.
- `develop` is 25 commits ahead of `main` (29 November 2026): the next release is due.
