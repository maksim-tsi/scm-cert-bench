#!/bin/bash
# prepare_public_release.sh
# 
# Prepares a sanitized version of the repository for public release
# by removing copyrighted textbook materials and training data.
#
# This script should be run BEFORE academic publication to create
# a clean repository that maintains academic integrity and copyright compliance.
#
# Usage: ./scripts/prepare_public_release.sh

set -e  # Exit on error

echo "================================================"
echo "SCM-Cert-Bench: Public Release Preparation"
echo "================================================"
echo ""
echo "This script will:"
echo "  1. Create a new 'public-release' branch"
echo "  2. Remove copyrighted textbook materials"
echo "  3. Remove training data (if exists)"
echo "  4. Update .gitignore for public repository"
echo ""
read -p "Are you sure you want to continue? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]
then
    echo "Aborted."
    exit 1
fi

echo ""
echo "Step 1: Creating public-release branch..."
git checkout -b public-release

echo ""
echo "Step 2: Removing textbook source materials..."
if [ -d "data/knowledge_base/textbooks/source" ]; then
    git rm -r data/knowledge_base/textbooks/source/
    echo "  ✓ Removed textbooks/source/"
else
    echo "  - textbooks/source/ not found (already removed)"
fi

echo ""
echo "Step 3: Removing processed textbook chapters..."
git rm data/knowledge_base/textbooks/KB-BOOK-*.md 2>/dev/null || echo "  - KB-BOOK-*.md files not found (already removed)"

echo ""
echo "Step 4: Removing CPIM Exam Content Manuals..."
if [ -d "data/knowledge_base/cpim" ]; then
    # Keep README but remove the actual CPIM files
    git rm data/knowledge_base/cpim/cpim-*.md 2>/dev/null || echo "  - CPIM files not found (already removed)"
    echo "  ✓ Removed CPIM source materials"
else
    echo "  - cpim/ directory not found (skipping)"
fi

echo ""
echo "Step 5: Removing raw extraction outputs..."
if [ -d "data/knowledge_base/textbooks/raw_outputs" ]; then
    git rm -r data/knowledge_base/textbooks/raw_outputs/
    echo "  ✓ Removed textbooks/raw_outputs/"
else
    echo "  - textbooks/raw_outputs/ not found (already removed)"
fi

echo ""
echo "Step 6: Removing training data (if exists)..."
if [ -d "training_data" ]; then
    git rm -r training_data/
    echo "  ✓ Removed training_data/"
else
    echo "  - training_data/ not found (skipping)"
fi

echo ""
echo "Step 7: Removing development session notes..."
echo "  ✓ Session notes removed as part of raw_outputs/ (Step 5)"

echo ""
echo "Step 8: Updating .gitignore for public repository..."
cat >> .gitignore << 'EOF'

# ================================================
# Public Release Exclusions
# ================================================
# These paths are permanently excluded from the public repository
# to maintain academic integrity and copyright compliance.
# See ADR-004 for full rationale.

# Textbook source materials (copyrighted)
data/knowledge_base/textbooks/source/
data/knowledge_base/textbooks/KB-BOOK-*.md

# CPIM Exam Content Manuals (copyrighted)
data/knowledge_base/cpim/cpim-*.md

# Raw extraction outputs (contain extensive quotes and session notes)
data/knowledge_base/textbooks/raw_outputs/

# Training data (prevents benchmark contamination)
training_data/
EOF

git add .gitignore
echo "  ✓ Updated .gitignore"

echo ""
echo "Step 9: Creating commit..."
git commit -m "Prepare public release: Remove copyrighted materials and training data

- Remove textbook source files (copyrighted materials)
- Remove processed textbook chapters (KB-BOOK-*.md)
- Remove CPIM Exam Content Manuals (copyrighted)
- Remove raw extraction outputs (extensive quotes)
- Remove training data to prevent benchmark contamination
- Update .gitignore for public repository

See ADR-004 for full documentation of this sanitization strategy."

echo ""
echo "================================================"
echo "Public Release Preparation Complete!"
echo "================================================"
echo ""
echo "Next steps:"
echo "  1. Review the changes:"
echo "     git log -1 --stat"
echo "     git diff main..public-release"
echo ""
echo "  2. Verify no sensitive files remain:"
echo "     git ls-files | grep -E '(KB-BOOK-|textbooks/source|raw_outputs)'"
echo ""
echo "  3. Test the repository:"
echo "     - Ensure benchmark files are intact"
echo "     - Verify generation pipeline still works with static_kb.jsonl"
echo "     - Check that evaluation harness runs correctly"
echo ""
echo "  4. If everything looks good, create new remote repository:"
echo "     git remote add public https://github.com/maksim-tsi/scm-cert-bench.git"
echo "     git push public public-release:main"
echo ""
echo "  5. Update paper references to point to public repository"
echo ""
echo "IMPORTANT: Do NOT merge public-release back into main!"
echo "           Keep development repo (main) and public repo separate."
echo ""
