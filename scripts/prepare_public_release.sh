#!/usr/bin/env bash
# Prepare or verify a sanitized public-release branch.
#
# This script removes tracked private/raw/internal artifacts from the current
# branch and leaves public benchmark files, normalized Silver data, answer-safe
# Gold input, code, tests, and public documentation.

set -euo pipefail

echo "SCM-Cert-Bench public release preparation"
echo

current_branch="$(git branch --show-current)"
if [[ -z "${current_branch}" ]]; then
  echo "ERROR: detached HEAD; switch to a release branch first." >&2
  exit 1
fi

echo "Current branch: ${current_branch}"
echo "Removing public-release exclusions from tracked state..."

git rm -r --ignore-unmatch \
  docs/paper \
  docs/exec-plans \
  docs/reports \
  docs/references \
  docs/requirements \
  data/benchmark_runs \
  data/dev_bench \
  data/numbers \
  data/knowledge_base/ctts \
  data/knowledge_base/cpim/raw_outputs \
  data/knowledge_base/textbooks/raw_outputs \
  data/knowledge_base/textbooks/KB-BOOK-001--designing-managing-sc.md \
  data/knowledge_base/textbooks/KB-BOOK-002--manufacturing-planning.md \
  data/knowledge_base/textbooks/KB-BOOK-003--managing-quality-scm.md \
  data/knowledge_base/textbooks/manifest.json \
  data/gold/golden_tasks_complete.jsonl

echo
echo "Sanitization removals applied. Run the audit commands before publishing:"
echo "  git ls-files | rg 'docs/(paper|exec-plans|reports|references|requirements)|data/(benchmark_runs|dev_bench|numbers)|raw_outputs|golden_tasks_complete'"
echo "  rg --hidden --glob '!.git/**' with the absolute-path and internal-host patterns from the release checklist"
echo "  ./venv/bin/pytest"
