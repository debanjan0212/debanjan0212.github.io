# Observability reference

**A cloud-neutral reference for an agentic application with full OpenTelemetry.** A browser UI, nine deterministic
domain agents, idempotent writes, and traces, metrics and browser RUM through an OpenTelemetry Collector to any OTLP
backend. Logs are JSON on stdout, carrying the trace ID.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/observability){ .md-button }
![ci](https://github.com/debanjan0212/observability/actions/workflows/ci.yml/badge.svg)

## What is in it

- Trace hierarchy from `browser.page_view` through `POST /events` to one span per agent.
- Collector with bounded batching, retry, queue and memory protection; export to Grafana/LGTM, Datadog, New Relic,
  Dynatrace, Elastic, Splunk or any OTLP system.
- Docker Compose, a Kubernetes template, Terraform/OpenTofu and Terragrunt foundations, Prometheus alert examples.
- Design docs: [HLD](https://github.com/debanjan0212/observability/blob/main/docs/HLD.md),
  [two ADRs](https://github.com/debanjan0212/observability/tree/main/docs),
  [production readiness](https://github.com/debanjan0212/observability/blob/main/docs/PRODUCTION-READINESS.md) and
  [cost model](https://github.com/debanjan0212/observability/blob/main/docs/COST-MODEL.md).

## Run it

```bash
git clone https://github.com/debanjan0212/observability.git && cd observability
cp .env.example .env && docker compose up --build     # http://localhost:8000
```

## Where it fits

The OpenTelemetry pattern here (one parent span per request, one child per agent, logs carrying `trace_id`) is the
same one agent-harness-sdk, Argus and Themis use.
