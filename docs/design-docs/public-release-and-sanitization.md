# Version Control and Publication Strategy Update

**Date:** November 1, 2025  
**Status:** Implemented

> Note (2026-03-20): The repository policy changed to **exclude copyrighted sources entirely**. See
> `docs/design-docs/adr/007-no-copyrighted-sources-in-repo.md`. This document is retained for historical context.

## Summary

This update implements a two-phase version control strategy that balances development collaboration needs with academic publication requirements.

## Changes Made

### 1. Created ADR-004: Textbook Version Control Strategy
**File:** `docs/design-docs/adr/004-textbook-version-control-strategy.md`

Documents the decision to:
- **Include** textbook materials in version control during development
- **Exclude** them from the public release repository
- Maintain academic integrity by preventing benchmark contamination
- Ensure copyright compliance for public distribution

### 2. Updated `.gitignore`
**File:** `.gitignore`

**Removed the following exclusions:**
```diff
- # Textbooks (copyrighted material - not for distribution)
- data/knowledge_base/textbooks/
- !data/knowledge_base/textbooks/README.md
- !data/knowledge_base/textbooks/manifest.json
- !data/knowledge_base/textbooks/KB-BOOK-*.md
- !data/knowledge_base/textbooks/raw_outputs/
```

**Result:** Textbook directories are now tracked in version control and will sync with remote.

### 3. Updated README.md
**File:** `README.md`

Added new section "Development vs. Public Release" that:
- Explains this is a development repository with textbook materials
- Documents what will be included/excluded in public release
- References ADR-004 for full documentation
- Updates the ADR list to include ADR-003 and ADR-004

### 4. Created Public Release Script
**File:** `scripts/prepare_public_release.sh`

Automated script that:
- Creates a `public-release` branch
- Removes copyrighted textbook materials
- Removes training data
- Updates `.gitignore` for public repository
- Creates commit with sanitization changes
- Provides clear next steps for publication

## Rationale

### Why Include Textbooks During Development?
1. **Team Collaboration:** All team members have synchronized access to source materials
2. **Reproducibility:** Complete audit trail of knowledge extraction process
3. **Quality Assurance:** Easy validation and debugging of MCQ generation
4. **Version Control:** Track changes to knowledge extraction methodology

### Why Exclude Textbooks Before Publication?
1. **Academic Integrity:** Prevents benchmark contamination and training data leakage
2. **Copyright Compliance:** Avoids distributing copyrighted materials
3. **Fair Evaluation:** Tests true model capabilities, not memorization
4. **Professional Standards:** Aligns with academic publishing best practices

## Two-Repository Strategy

### Development Repository (Current)
- **Purpose:** Research collaboration and development
- **Access:** Private, team members only
- **Contains:** 
  - ✅ Full textbook materials
  - ✅ Raw extraction outputs
  - ✅ Training data
  - ✅ Development session notes
  - ✅ All benchmark files

### Public Repository (Future)
- **Purpose:** Academic publication and open-source distribution
- **Access:** Public, open-source
- **Contains:**
  - ✅ Final benchmark dataset
  - ✅ Generation pipeline code
  - ✅ Evaluation harness
  - ✅ Extracted knowledge base facts (derivative work)
  - ❌ Textbook source materials
  - ❌ Raw extraction outputs
  - ❌ Training data

## Next Steps

### Immediate (Development Phase)
1. ✅ Commit changes to development repository
2. ✅ Push to remote to sync with team
3. ✅ Continue normal development workflow

### Before Publication
1. Run `./scripts/prepare_public_release.sh`
2. Review and test the sanitized `public-release` branch
3. Create new public GitHub repository
4. Push `public-release` branch to public repository
5. Update paper to reference public repository
6. Submit for publication

## Files Modified

```
├── .gitignore                                              [MODIFIED]
├── README.md                                               [MODIFIED]
├── docs/design-docs/adr/004-textbook-version-control-strategy.md      [CREATED]
└── scripts/prepare_public_release.sh                       [CREATED]
```

## Impact

### Positive
- ✅ Full development collaboration enabled
- ✅ Academic integrity preserved for publication
- ✅ Clear separation between development and public versions
- ✅ Automated sanitization process
- ✅ Copyright compliance

### Risk Mitigation
- Clear documentation prevents accidental public exposure
- Automated script reduces manual error
- Two-repository strategy prevents accidental merges
- Team aware of distinction between dev and public repos

## Questions?

See **ADR-004** for comprehensive documentation of this decision, including:
- Full context and rationale
- Alternative approaches considered
- Implementation details
- Consequences and trade-offs
- Mitigation strategies

## Related Documents

- [ADR-001: Multi-Modal Persistent Knowledge Layer](./adr/001-persistent-knowledge-layer.md)
- [ADR-002: Phased KB Implementation Strategy](./adr/002-phased-kb-implementation.md)
- [ADR-003: Hybrid Strategy for Textbook-Grounded MCQs](./adr/003-textbook-mcq-generation.md)
- [ADR-004: Textbook Version Control Strategy](./adr/004-textbook-version-control-strategy.md)
