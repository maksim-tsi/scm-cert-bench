# ADR 008: Medallion Data Architecture and PostgreSQL Gold Layer

## Status

Accepted.

## Context

SCM-Cert-Bench combines heterogeneous inputs: Cognitive Task Templates, retail quantitative rows, port and terminal entities, and economic story templates. Direct generation from raw files is brittle because formats differ, identifiers are unstable, and provenance is hard to audit.

## Decision

Use a Bronze/Silver/Gold medallion architecture:

- Bronze: raw local source and intermediate material. Bronze inputs are not part of the public release.
- Silver: normalized committed JSON artifacts under `data/silver/`.
- Gold: curated task records loaded into an isolated PostgreSQL benchmark database through `SCM_BENCH_DB_URL`.

The Gold PostgreSQL layer is dedicated to SCM-Cert-Bench. It must not share a database with agent-memory, YAAM, or unrelated systems, because that would risk train-on-test contamination.

## Consequences

Benefits:

- Stable public Silver artifacts support reproducible generation.
- SQL schemas improve validation and queryability for curated Gold tasks.
- Generated tasks can retain provenance to their source CTT, domain row, and story template.
- Public evaluation inputs can be exported without hidden answers.

Tradeoffs:

- Full regeneration requires access to private Bronze inputs and a configured database.
- Public users should treat committed Silver, benchmark JSONL, and answer-safe Gold files as the primary public artifacts.
