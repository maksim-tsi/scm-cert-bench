# Knowledge Base README

This directory contains the hybrid knowledge base used for generating the SCM-Cert-Bench questions.

## Current Implementation (Prototype Phase)

As documented in **[ADR-002](../../docs/design-docs/adr/002-phased-kb-implementation.md)**, we are using a phased approach for knowledge base development:

### Phase 1: JSONL Prototype (Current)

**Files:**
- `static_kb.jsonl` - Static facts from textbooks and ASCM CPIM materials
- `live_kb.jsonl` - Dynamically extracted data about logistics infrastructure
- `textbooks/` - Academic textbook metadata (sources live outside git)
- `cpim/` - ASCM CPIM Exam Content Manuals (professional certification standards)

**Purpose:** Rapid prototyping and validation of benchmark generation pipeline with 20-30 initial questions.

**Sources:**
- **ASCM CPIM Exam Content Manuals** (see `cpim/README.md`) - Professional competencies and certification standards
- **SCM Textbooks** (see `textbooks/manifest.json`) - Academic domain knowledge
- **UN/LOCODE Database** - Standardized location codes for logistics
- **OpenStreetMap** - Geographic data for route calculations
- **Web APIs** - Live logistics data (port operations, shipping routes)

### Phase 2: Persistent Knowledge Layer (Planned for MVP)

**Architecture:** Multi-modal database system as specified in **[ADR-001](../../docs/design-docs/adr/001-persistent-knowledge-layer.md)**
- **PostgreSQL** - Structured tabular data (ports, terminals, routes, capacities)
- **Neo4j** - Graph-based relational data (entity relationships, network topology)
- **Qdrant** - Vectorized semantic data (textbook embeddings, procedural knowledge)

**Migration Timeline:** After prototype validation (4-8 weeks post-prototype)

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

## Textbooks Directory

See `textbooks/README.md` for details on textbook management and the metadata-only reference system.

**Key Files:**
- `manifest.json` - Catalog of all textbook references
- `KB-BOOK-XXX-*.md` - Individual book metadata files with YAML front matter
- Local-only sources: `data/textbooks/source/` (gitignored; see `data/textbooks/README.md`)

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

## Migration to Persistent Layer

When transitioning to Phase 2 (MVP):

1. Review `db_migration_hints` in all JSONL records
2. Run migration scripts (to be developed): `scripts/migrate_kb_to_persistent.py`
3. Validate data integrity post-migration
4. Update `generation/pipeline.py` to use `PersistentKnowledgeBase` backend
5. Regenerate benchmark and compare with JSONL-based output for consistency

See **[ADR-002](../../docs/design-docs/adr/002-phased-kb-implementation.md)** for detailed migration strategy.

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

- **[ADR-001](../../docs/design-docs/adr/001-persistent-knowledge-layer.md)** - Persistent Knowledge Layer Architecture
- **[ADR-002](../../docs/design-docs/adr/002-phased-kb-implementation.md)** - Phased Implementation Strategy
- **[Textbook Management](./textbooks/README.md)** - Textbook reference system
- **[Repo Structure](../../docs/design-docs/repo-structure.md)** - Overall repository organization

---

**Last Updated:** 2025-11-01  
**Current Phase:** Prototype (JSONL-based)  
**Next Milestone:** Validate 20-30 prototype questions before migrating to persistent layer
