# **ADR-007: No Copyrighted Source Manuals/Books in the Repository**

*   **Status:** Accepted
*   **Date:** 2026-03-20
*   **Deciders:** Maksim Ilin
*   **Last Updated:** 2026-03-20

---

## **1. Context**

SCM-Cert-Bench development may require access to copyrighted materials (e.g., textbooks, ASCM/APICS CPIM manuals) to
perform local knowledge extraction and question generation workflows. However, committing copyrighted sources into the
repository creates unacceptable legal and distribution risk and complicates open collaboration.

We need a workflow that:
- Keeps the repository safe to share/publish by default.
- Allows local development workflows that depend on copyrighted sources.
- Preserves reproducibility via metadata + derived artifacts (facts, benchmark JSONL), without storing the sources.

---

## **2. Decision**

The SCM-Cert-Bench repository will **not** contain copyrighted source manuals/books.

### **2.1 Local-only source directories**

Store local copies of copyrighted sources under gitignored directories:
- Textbooks: `data/textbooks/source/`
- CPIM manuals: `data/cpim/source/`

The repository keeps only placeholder documentation:
- `data/textbooks/README.md`
- `data/cpim/README.md`

### **2.2 Metadata references**

Metadata files may include `source_file` pointers, but they must be **repo-relative** paths into the local-only source
directories (they may not exist on a fresh clone):
- Textbooks metadata: `data/knowledge_base/textbooks/manifest.json`, `data/knowledge_base/textbooks/KB-BOOK-*.md`
- CPIM metadata: `data/knowledge_base/cpim/KB-CPIM-*.md`

### **2.3 Derived artifacts**

Allowed to commit:
- Benchmark datasets under `data/benchmark/`
- Knowledge base facts under `data/knowledge_base/*.jsonl`
- Documentation, prompts, scripts, and reports that do not embed copyrighted source text verbatim.

If any “raw outputs” are found to contain extensive verbatim excerpts, they must be moved to a private location and
excluded from git in a follow-up change.

---

## **3. Consequences**

### **Positive**
- Repo is safe to publish/share by default.
- Contributors can work without handling copyrighted blobs in git history.
- Source-file pointers keep workflows unblocked for local setups.

### **Negative**
- Fresh clones cannot run source-dependent extraction without installing local sources.
- Some workflows require clear setup docs for local source placement.

---

## **4. Related**
- Earlier private-repository source-control policies are superseded by this public-release policy.
