# **ADR-001: Adopting a Multi-Modal Persistent Knowledge Layer for Benchmark Generation**

*   **Status:** Accepted (Implementation timeline superseded by ADR-002)
*   **Date:** 2025-09-27
*   **Deciders:** Maksim Ilin, Dmitry Pavlyuk
*   **Last Updated:** 2025-11-01

> **Note**: This ADR defines the target architecture for the SCM-Cert-Bench knowledge base. However, ADR-002 establishes a phased implementation approach where a JSONL prototype will be built first, followed by migration to this persistent layer architecture for the MVP. The architectural decisions in this document remain valid and will be implemented in Phase 2.

---
## **1. Context**

Our research project requires the creation of `SCM-Cert-Bench`, a high-fidelity benchmark for evaluating an SCM Multi-Agent System (MAS). The generation of this benchmark depends on a robust and queryable **Knowledge Base (KB)**. Concurrently, a separate research project is developing a sophisticated, multi-layered memory architecture for MAS, which includes a `Persistent Knowledge Layer` composed of specialized databases (Ilin & Pavlyuk, 2025b).

The decision at hand is **how to architect the `SCM-Cert-Bench_KB`**. The initial plan was to use a simple, flat-file structure (e.g., CSV, JSONL). The alternative is to leverage the more powerful, multi-modal `Persistent Knowledge Layer` from the parallel memory project as the back-end infrastructure for our benchmark's KB.

---
## **2. Decision**

We have decided to **adopt the `Persistent Knowledge Layer` architecture as the back-end for the `SCM-Cert-Bench_KB`**.

Specifically, this means:
1.  The `SCM-Cert-Bench_KB` will be implemented as a unified system comprising three specialized databases: **PostgreSQL** for structured tabular data, **Neo4j** for graph-based relational data, and **Qdrant** for vectorized document/experiential data.
2.  The **Benchmark Generation Pipeline (`pipeline.py`) will be refactored** to query this multi-modal KB instead of simple flat files.
3.  A **strict methodological firewall** will be enforced: only the data storage components (`PostgreSQL`, `Neo4j`, `Qdrant`) of the memory architecture will be used. The agentic reasoning components (e.g., `Operating Memory`, `Knowledge Lifecycle Engine`) are explicitly excluded from the generation process to prevent methodological circularity.

---
## **3. Rationale & Consequences**

**Rationale:**
*   **Enables Higher Complexity Questions:** A multi-modal KB allows our generation pipeline to construct questions that require reasoning across different types of knowledge (e.g., joining structured port data from PostgreSQL with relational shipping lane data from Neo4j). This would be extremely difficult with a flat-file KB and directly supports our goal of creating a challenging, realistic benchmark.
*   **Increases Methodological Rigor:** Using production-grade databases enforces a higher degree of structure, schema validation, and query precision, making our entire data management process more robust and reproducible.
*   **Synergy Between Research Projects:** This decision creates a powerful and efficient synergy. We leverage the advanced data architecture from the memory project to build a better benchmark, and in turn, the data curation and schema design for the benchmark provides a real-world, high-quality dataset for the memory project to utilize (in its own isolated `MAS_Development_KB` instance).

**Consequences:**
*   **Positive:** The `SCM-Cert-Bench` will be more sophisticated, capable of supporting a richer and more complex set of test questions. Our paper's methodological contribution is strengthened.
*   **Negative:** The engineering overhead for Stage 1 (Knowledge Engineering) and Stage 2 (Pipeline Development) is increased. We must now include tasks for schema design, database population, and writing more complex query logic in our pipeline script. This risk is deemed acceptable given the significant increase in the quality of the final benchmark.

---
## **4. Implementation Plan & Service Allocation**

The implementation will adhere to our established hybrid development workflow, with services allocated as follows:

| Service | Server / Environment | Stage Used | Functional Role & Requirements |
| :--- | :--- | :--- | :--- |
| **PostgreSQL** | `skz-stg` | Stage 1 (Population), Stage 2 (Generation) | **Primary Store for Structured Data:** Will host the tabular data for ports, terminals, etc., extracted via the Parallel Platform API. Requires a stable, persistent instance with a well-defined schema. |
| **Neo4j** | `skz-stg` | Stage 1 (Population), Stage 2 (Generation) | **Primary Store for Relational Data:** Will model the relationships between entities (e.g., `(Terminal)-[:LOCATED_IN]->(Port)`). Requires a stable, persistent instance. |
| **Qdrant** | `skz-stg` | Stage 1 (Population), Stage 2 (Generation) | **Primary Store for Vectorized Data:** Will host vectorized chunks of text from SCM textbooks and regulatory documents for procedural knowledge lookup. Requires a stable, persistent instance. |
| **Data Ingestion & Schema Management Scripts** | `MacBook` | Stage 1 (Population) | Scripts written locally to connect to the `skz-stg` databases, define schemas (e.g., using `SQLAlchemy`, `Neomodel`), and execute the one-time population of the KB from our source files. |
| **Benchmark Generation Pipeline (`pipeline.py`)** | **Development:** `MacBook` <br>**Execution:** `skz-stg` | Stage 2 (Generation) | The core script will be developed locally but **executed on `skz-stg`** to ensure it has low-latency network access to the three databases it needs to query during the full-scale generation run. |
| **Memory Project R&D** | `skz-dev` | (Parallel Track) | A completely separate, isolated instance of the full memory architecture (including `Redis`, `PostgreSQL`, `Neo4j`, `Qdrant`) will be hosted on `skz-dev`. **This environment is explicitly firewalled from `skz-stg`** to prevent data contamination. |

This clear separation ensures that the stable, "production" environment for our benchmark generation on `skz-stg` is never affected by experimental changes made during the memory project's development on `skz-dev`.