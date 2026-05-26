# Knowledge Base

This directory documents public knowledge-base policy for SCM-Cert-Bench.

The public repository includes normalized Silver artifacts under `data/silver/` and policy notes here. It excludes copyrighted source materials, raw extraction outputs, NotebookLM sessions, and private working files.

## Public Files

- `cpim/README.md`: public note about local-only CPIM source handling.
- `textbooks/README.md`: public note about local-only textbook source handling.

## Private Source Policy

Copyrighted textbooks and CPIM manuals are not committed. Maintainers with appropriate rights may place local copies under ignored paths:

- `data/textbooks/source/`
- `data/cpim/source/`

Raw extraction outputs are also ignored and are not part of the public release.

## Persistent Layer

The Gold layer uses PostgreSQL models under `src/database/`. Benchmark database connections must use `SCM_BENCH_DB_URL` and must remain isolated from any agent-memory or YAAM databases.

## JSONL Schema

Both JSONL files follow this structure for forward compatibility with database migration:

```json
{
  "fact_id": "KB-XXXX",
  "fact_type": "structured|relational|document",
  "source": "ASCM_CPIM|ISBN|UN_LOCODE|OSM|API",
  "category": "port|terminal|route|procedure|regulation",
  "content": {
    // Fact-specific data
  },
  "metadata": {
    "created_at": "YYYY-MM-DD",
    "updated_at": "YYYY-MM-DD",
    "version": "1.0.0",
    "quality_score": 0.95
  },
  "db_migration_hints": {
    "target_db": "postgresql|neo4j|qdrant",
    "target_table": "table_name",
    "target_collection": "collection_name",
    "target_node_type": "NodeType"
  }
}
```

## Update Procedures

### Static KB (`static_kb.jsonl`)
- **Update Frequency:** On-demand when new textbook sources are added
- **Process:** Manual curation with version control
- **Validation:** Run `scripts/validate_benchmark.py` after updates
- **Quality Control:** Peer review required for all additions

### Live KB (`live_kb.jsonl`)
- **Update Frequency:** Quarterly (recommended) or before major benchmark generation runs
- **Process:** Automated scraping/API fetching with validation
- **Data Sources:** 
  - UN/LOCODE updates (annual)
  - Port/terminal data (quarterly)
  - Transportation routes (quarterly)
- **Validation:** Automated quality checks for data freshness and completeness

## Development Workflow

### Adding Facts to Static KB

1. Create fact with unique `fact_id` following pattern: `KB-SSSS-NNNN`
   - `SSSS`: Source code (CPIM, BOOK, etc.)
   - `NNNN`: Sequential number
2. Add complete metadata including source attribution
3. Include `db_migration_hints` for future migration
4. Validate with schema checker
5. Commit with descriptive message

### Refreshing Live KB

```bash
# Run the live data extraction script
python scripts/extract_live_kb.py --sources all --validate

# Verify data quality
python scripts/validate_benchmark.py --kb-only

# Commit with timestamp
git add data/knowledge_base/live_kb.jsonl
git commit -m "Update live KB - $(date +%Y-%m-%d)"
```

## Quality Metrics

We track knowledge base quality through:
- **Coverage**: Percentage of CTT templates with sufficient grounding facts
- **Freshness**: Days since last update for live data sources
- **Accuracy**: Validation pass rate for facts
- **Completeness**: Required fields present in all records
- **Traceability**: All facts have valid source attribution

**Current Goals:**
- 100% of CTT templates supported by KB facts
- Live KB refreshed within 90 days
- 95%+ validation pass rate
- Zero missing required fields

## References

- `docs/design-docs/adr/007-no-copyrighted-sources-in-repo.md`
- `docs/design-docs/adr/008-data-medallion-architecture.md`
- `docs/design-docs/repo-structure.md`
