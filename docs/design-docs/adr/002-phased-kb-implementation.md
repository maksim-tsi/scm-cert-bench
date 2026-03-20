---
title: "ADR-002: Phased Knowledge Base Implementation (JSONL Prototype → Persistent Layer MVP)"
author: "Maksim Ilin"
date: "2025-11-01"
version: "1.0.0"
status: "Accepted"
reviewers: "Dmitry Pavlyuk"
last_updated: "2025-11-01"
---

# ADR-002: Phased Knowledge Base Implementation (JSONL Prototype → Persistent Layer MVP)

## Status

**Accepted** - Supersedes the immediate implementation timeline of ADR-001

## Context

ADR-001 established that the SCM-Cert-Bench knowledge base should ultimately be built on a multi-modal Persistent Knowledge Layer (PostgreSQL + Neo4j + Qdrant). However, implementing this architecture from the start introduces significant engineering overhead that could delay the initial prototype and validation of our benchmark generation pipeline.

We face a critical decision about **implementation sequencing**:
- **Option A**: Implement the full persistent layer immediately before generating any benchmark questions
- **Option B**: Start with a simpler JSONL-based KB for rapid prototyping, then migrate to the persistent layer for the MVP

The core tension is between:
1. **Engineering rigor** (building the "right" architecture from day one)
2. **Research velocity** (validating the benchmark concept quickly)

## Decision

We will adopt a **phased implementation approach**:

### Phase 1: Prototype (Current Stage)
- **Knowledge Base Format**: Simple JSONL flat files (`static_kb.jsonl`, `live_kb.jsonl`)
- **Scope**: Generate initial 20-30 benchmark questions to validate:
  - CTT template design
  - Question generation logic
  - SHACL validation schemas
  - Evaluation harness functionality
- **Timeline**: 2-4 weeks
- **Infrastructure**: Local development on MacBook, minimal dependencies

### Phase 2: MVP (Post-Prototype Validation)
- **Knowledge Base Format**: Multi-modal Persistent Layer (PostgreSQL + Neo4j + Qdrant) as specified in ADR-001
- **Scope**: Full 150-question benchmark with complete hybrid KB
- **Timeline**: 6-8 weeks post-prototype
- **Infrastructure**: Deployment on `skz-stg` server as specified in ADR-001

### Migration Path
A clear migration strategy will ensure continuity:
1. JSONL files in Phase 1 will be designed with schema compatibility in mind
2. Migration scripts will be developed to transform JSONL → Database schemas
3. The `pipeline.py` will use a KB abstraction layer that can swap backends
4. All generated prototype questions will be preserved for comparison testing

## Rationale

### Why Start with JSONL (Prototype)?

**Speed to First Validation:**
- Eliminates infrastructure setup overhead (no database configuration, server access, network debugging)
- Enables immediate focus on core research questions: CTT design, question quality, evaluation metrics
- Allows rapid iteration on KB schema without database migrations

**Lower Risk:**
- If the benchmark concept proves flawed, we haven't invested weeks in database architecture
- Can pivot on KB structure easily with simple file edits
- Minimal dependencies = fewer potential points of failure

**Sufficient for Prototype Scope:**
- 20-30 questions don't require the performance benefits of databases
- Prototype validation questions are more about *quality* than *complexity*
- Simple joins and lookups can be handled in Python/Pandas

### Why Migrate to Persistent Layer (MVP)?

**Enables ADR-001's Core Benefits:**
- Complex multi-source queries become tractable (e.g., joining port data with shipping lane graphs)
- Vector similarity search in Qdrant enables sophisticated knowledge retrieval
- Graph queries in Neo4j enable relational reasoning questions

**Necessary for Full Scale:**
- 150 questions with complex CTTs will require efficient querying
- Performance and reliability become critical for reproducible benchmark generation
- Enforces schema rigor necessary for publication-quality dataset

**Research Synergy:**
- Aligns with the memory architecture project's timeline
- Allows parallel development: prototype validates concept while infrastructure matures
- Production-ready KB becomes reusable asset for future research

## Consequences

### Positive
✅ **Faster initial validation**: Can have working prototype in 2-4 weeks instead of 8-12 weeks
✅ **De-risked investment**: Only build complex infrastructure after validating the concept
✅ **Clearer requirements**: Prototype will reveal actual KB query patterns, informing database schema design
✅ **Parallel workstreams**: Infrastructure setup can happen alongside prototype validation
✅ **Academic publication path preserved**: Final benchmark will still use the rigorous multi-modal KB

### Negative
⚠️ **Migration effort**: Will need to invest 1-2 weeks in data migration and testing
⚠️ **Potential rework**: If JSONL schema is poorly designed, migration could require question regeneration
⚠️ **Delayed access to complex queries**: Prototype questions will be simpler due to JSONL limitations
⚠️ **Two codepaths to maintain**: `pipeline.py` must support both backends during transition period

### Risk Mitigation
- **Schema design**: Design JSONL schema with database migration in mind from day one
- **Abstraction layer**: Implement `KnowledgeBaseInterface` class that both JSONL and DB backends implement
- **Documentation**: Clearly mark prototype questions and maintain version control
- **Test coverage**: Ensure test suite validates both KB backends produce equivalent results

## Implementation Details

### Phase 1: JSONL Prototype Structure

```
data/knowledge_base/
├── static_kb.jsonl          # Static facts (manually curated)
├── live_kb.jsonl            # Live data (web-scraped, API-fetched)
├── textbooks/               # Textbook metadata (existing)
└── README.md                # Updated with phased approach
```

**JSONL Schema** (designed for forward compatibility):
```json
{
  "fact_id": "KB-0001",
  "fact_type": "structured|relational|document",
  "source": "ASCM_CPIM|TextbookISBN|APIEndpoint",
  "content": {...},
  "metadata": {...},
  "db_migration_hints": {
    "target_table": "ports",
    "target_collection": "textbook_chunks",
    "target_graph_node": "Terminal"
  }
}
```

### Phase 2: Persistent Layer Architecture

Follows ADR-001 specification exactly:
- **PostgreSQL**: Structured data (ports, terminals, routes)
- **Neo4j**: Relational data (entity relationships, network topology)
- **Qdrant**: Vectorized data (textbook embeddings, semantic search)

### KB Abstraction Layer

```python
# generation/kb_interface.py
class KnowledgeBaseInterface(ABC):
    @abstractmethod
    def query_structured(self, query: dict) -> List[dict]:
        pass
    
    @abstractmethod
    def query_relational(self, query: dict) -> List[dict]:
        pass
    
    @abstractmethod
    def query_semantic(self, query: str, top_k: int) -> List[dict]:
        pass

class JSONLKnowledgeBase(KnowledgeBaseInterface):
    """Phase 1: File-based implementation"""
    pass

class PersistentKnowledgeBase(KnowledgeBaseInterface):
    """Phase 2: Database-backed implementation"""
    pass
```

## Timeline & Milestones

### Phase 1: Prototype (Weeks 1-4)
- **Week 1**: Implement JSONL KB with basic facts, create 5 QMCO questions
- **Week 2**: Add 5 QOPT questions, validate SHACL schemas
- **Week 3**: Add 10 QANA/QDES/QEVAL questions, test evaluation harness
- **Week 4**: Refine CTTs based on testing, document findings

**Exit Criteria**: 
- 20-30 validated questions across all CTT types
- Evaluation harness successfully measures agent performance
- Prototype findings documented in `docs/reports/`

### Phase 2: MVP Migration (Weeks 5-12)
- **Weeks 5-6**: Set up PostgreSQL/Neo4j/Qdrant on `skz-stg`, design schemas
- **Weeks 7-8**: Implement migration scripts, populate databases
- **Weeks 9-10**: Implement `PersistentKnowledgeBase` class, generate full 150 questions
- **Weeks 11-12**: Validation, adversarial variants, final testing

**Exit Criteria**:
- Full 150-question benchmark generated from persistent KB
- All questions pass SHACL validation
- Performance benchmarks meet requirements (< 5s per question generation)

## References

- **ADR-001**: Persistent Knowledge Layer architecture specification
- **Project Timeline**: See `docs/exec-plans/project-roadmap.md` (to be created)
- **Migration Guide**: See `docs/exec-plans/kb-migration-guide.md` (to be created)

## Review & Approval

This phased approach was discussed and approved on 2025-11-01. It represents a practical balance between research velocity and architectural rigor, allowing us to validate the benchmark concept quickly while preserving the path to the more sophisticated persistent layer infrastructure.

---

**Decision Log:**
- 2025-11-01: Initial decision - Phased implementation approach accepted
- 2025-11-01: Confirmed this supersedes ADR-001's immediate implementation timeline but preserves its architectural target
