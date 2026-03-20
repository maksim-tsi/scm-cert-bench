# **ADR-004: Textbook Version Control and Pre-Publication Data Sanitization Strategy**

*   **Status:** Superseded
*   **Date:** 2025-11-01
*   **Deciders:** Maksim Ilin, Dmitry Pavlyuk
*   **Last Updated:** 2026-03-20

> **Superseded by:** ADR-007 (`docs/design-docs/adr/007-no-copyrighted-sources-in-repo.md`).  
> The repository no longer commits copyrighted source manuals/books; sources are local-only under gitignored
> `data/textbooks/` and `data/cpim/`.

---

## **1. Context**

The `SCM-Cert-Bench` project uses copyrighted textbook materials during development to:
1. Generate domain knowledge facts for the Static Knowledge Base
2. Create grounded MCQ examples and benchmarks
3. Validate the quality and accuracy of generated questions
4. Enable reproducibility during research and development

However, for academic publication and public release, we face two competing requirements:

**During Development:**
- Need full access to source textbooks and training data
- Require complete version control history for collaboration
- Must ensure all team members have synchronized copies
- Want to track changes to knowledge extraction and MCQ generation

**For Publication:**
- Must maintain academic integrity by preventing benchmark contamination
- Should avoid distributing copyrighted textbook materials
- Need to release a clean dataset that tests true model capabilities
- Must comply with copyright and fair use considerations

The question is: **How do we manage version control during development while preparing for a clean public release?**

---

## **2. Decision**

We will adopt a **two-repository strategy** with the following approach:

### **Phase 1: Development (Current - Before Publication)**

**Version Control Policy:**
- **INCLUDE** textbook materials (`data/knowledge_base/textbooks/`) in version control
- **INCLUDE** raw outputs from knowledge extraction (`raw_outputs/`)
- **INCLUDE** training data and intermediate artifacts
- **SYNC** all materials with remote repository for team collaboration

**Rationale:**
- Enables full reproducibility of the research process
- Allows team members to validate and iterate on knowledge extraction
- Maintains complete audit trail for academic rigor
- Facilitates debugging and quality assurance

### **Phase 2: Pre-Publication Sanitization**

Before public release, we will create a **clean fork** of the repository with the following exclusions:

**Materials to Remove:**
```
data/knowledge_base/textbooks/source/          # Original textbook markdown
data/knowledge_base/textbooks/KB-BOOK-*.md     # Processed textbook chapters
data/knowledge_base/textbooks/raw_outputs/     # NotebookLM extraction outputs
training_data/                                 # Any training examples (if added)
```

**Materials to Retain:**
```
data/benchmark/                                # Final benchmark JSONL files
data/knowledge_base/static_kb.jsonl            # Extracted facts (derivative work)
data/knowledge_base/live_kb.jsonl              # Web-scraped data (clean)
generation/                                    # Generation pipeline code
evaluation/                                    # Evaluation harness
```

**Process:**
1. Create a new branch `public-release` from `main`
2. Remove sensitive materials using `git filter-branch` or `BFG Repo-Cleaner`
3. Verify no copyright-protected content remains
4. Create new remote repository for public distribution
5. Update documentation to reference the clean repository

### **Justification for Exclusions**

**Textbooks:** Copyrighted materials used under fair use for research; not appropriate for public distribution

**Raw Outputs:** Contain extensive verbatim quotes from textbooks; removing prevents benchmark contamination

**Training Data:** If models train on examples too similar to test cases, it invalidates the benchmark

---

## **3. Implementation**

### **Immediate Actions (Development Phase)**

1. **Update `.gitignore`** to REMOVE textbook exclusions:
   ```diff
   - # Textbooks (copyrighted material - not for distribution)
   - data/knowledge_base/textbooks/
   - !data/knowledge_base/textbooks/README.md
   - !data/knowledge_base/textbooks/manifest.json
   - !data/knowledge_base/textbooks/KB-BOOK-*.md
   - !data/knowledge_base/textbooks/raw_outputs/
   ```

2. **Commit and sync** all textbook materials to remote

3. **Update README.md** to document this temporary inclusion and future sanitization plan

### **Pre-Publication Actions (Before Public Release)**

1. **Create sanitization script** (`scripts/prepare_public_release.sh`):
   ```bash
   #!/bin/bash
   # Remove copyrighted textbook materials and training data
   
   git checkout -b public-release
   
   # Remove textbook source files
   git rm -r data/knowledge_base/textbooks/source/
   git rm data/knowledge_base/textbooks/KB-BOOK-*.md
   git rm -r data/knowledge_base/textbooks/raw_outputs/
   
   # Remove any training data (if exists)
   git rm -rf training_data/ 2>/dev/null || true
   
   # Update .gitignore to permanently exclude these paths
   echo "# Excluded from public release" >> .gitignore
   echo "data/knowledge_base/textbooks/source/" >> .gitignore
   echo "data/knowledge_base/textbooks/KB-BOOK-*.md" >> .gitignore
   echo "data/knowledge_base/textbooks/raw_outputs/" >> .gitignore
   echo "training_data/" >> .gitignore
   
   # Commit changes
   git commit -m "Prepare public release: Remove copyrighted materials and training data"
   
   echo "Public release branch prepared. Review changes before pushing."
   ```

2. **Document in README** the distinction between development and public repositories

3. **Create new GitHub repository** for public release

4. **Publish paper** referencing only the clean, public repository

---

## **4. Consequences**

### **Positive**

✅ **Full Development Collaboration:** Team has complete access to all materials during research

✅ **Academic Integrity:** Public release contains no training data or textbook sources

✅ **Copyright Compliance:** Copyrighted materials remain internal; only derivative facts published

✅ **Reproducible Research:** Development repository maintains full provenance and audit trail

✅ **Benchmark Security:** Prevents models from training on test-like examples

### **Negative**

⚠️ **Two Repositories to Maintain:** Requires discipline to keep development and public repos aligned

⚠️ **Manual Sanitization Process:** Pre-publication cleanup requires careful review

⚠️ **Potential for Leakage:** Must ensure no accidental commits of sensitive materials to public repo

### **Mitigation Strategies**

1. **Clear Naming Convention:** Use `scm-cert-bench-dev` (private) vs `scm-cert-bench` (public)

2. **Automated Validation:** Create CI/CD checks to verify public repo contains no excluded materials

3. **Documentation:** Maintain clear README in both repos explaining their relationship

4. **Access Control:** Keep development repo private until publication; make only public repo open-source

---

## **5. Alternatives Considered**

### **Alternative 1: Always Exclude Textbooks from Version Control**

**Rejected** because:
- Makes team collaboration difficult (manual file sharing)
- Reduces reproducibility during research phase
- Complicates validation and debugging
- No audit trail for knowledge extraction process

### **Alternative 2: Use Git Submodules for Sensitive Data**

**Rejected** because:
- Adds complexity to the repository structure
- Still requires maintaining separate repositories
- Does not fundamentally solve the sanitization problem

### **Alternative 3: Single Repository with Branch Protection**

**Rejected** because:
- Risk of accidental merge of development branch to public
- Git history retains deleted files (requires force-push to remove)
- Cleaner to maintain separate repositories with clear boundaries

---

## **6. Related Decisions**

- **ADR-001:** Multi-Modal Persistent Knowledge Layer
- **ADR-002:** Phased KB Implementation Strategy
- **ADR-003:** Hybrid Strategy for Generating Textbook-Grounded MCQs

---

## **7. Notes**

This decision balances the practical needs of research collaboration with the ethical requirements of academic publication. The two-phase approach allows us to work efficiently during development while ensuring a clean, academically sound public release.

**Key Principle:** Development requires transparency and completeness; publication requires cleanliness and integrity. We optimize for both by separating the phases.
