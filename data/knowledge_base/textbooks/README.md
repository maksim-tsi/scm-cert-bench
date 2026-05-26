# Textbook Source Handling

## Purpose

Document how SCM-Cert-Bench handles textbook source materials.

The full content of copyrighted books is **not committed to the repository**. Place local copies under the
gitignored directory `data/textbooks/source/` (see `data/textbooks/README.md`).

## Public Repository Policy

The public repository does not include textbook source text, metadata files derived from private source handling, raw extraction outputs, or NotebookLM sessions.

Public benchmark artifacts are limited to curated and normalized datasets that are safe to distribute.

## Local-Only Structure

Private maintainer environments may use:

- `data/textbooks/source/` - local textbook source files
- `data/knowledge_base/textbooks/` - local metadata and working files

Both source and working files must remain ignored unless a maintainer has confirmed they are safe and appropriate for public release.

## Public Structure

- `README.md` — This file

## Best Practices

1. Never commit copyrighted book content.
2. Keep source files under ignored local-only paths.
3. Keep generated run outputs under `results/` or `artifacts/`.
4. Publish only curated, validated, distribution-safe artifacts.
