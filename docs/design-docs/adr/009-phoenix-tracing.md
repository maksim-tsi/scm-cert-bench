# ADR 009: Phoenix Tracing for Generator Observability

## Status

Accepted.

## Context

The synthetic task generator can call LLM providers through OpenRouter and validate responses with Pydantic schemas. Prompt failures, malformed JSON, and schema drift are easier to debug when maintainers can inspect traces for each generation call.

## Decision

Use Arize Phoenix and OpenInference instrumentation as optional tracing for generator workflows.

Tracing is enabled only when `PHOENIX_COLLECTOR_ENDPOINT` is configured. A typical local endpoint is:

```text
http://localhost:6006/v1/traces
```

The generator should record prompt, response, token usage, latency, and validation context where supported by the instrumentation.

## Consequences

Benefits:

- Maintainers can debug malformed generations with trace-level evidence.
- Observability remains optional for users who only consume the public dataset.
- Tracing configuration stays outside source control in `.env`.

Tradeoffs:

- Generation environments that enable tracing need Phoenix/OpenInference dependencies.
- Trace exports and debug ledgers are run artifacts and must remain under ignored `results/` or `artifacts/` paths.
