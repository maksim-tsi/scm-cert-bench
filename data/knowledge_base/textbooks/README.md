# Textbooks (Markdown)

## Purpose
Store **metadata** for textbook sources used as static grounding for benchmark generation.

The full content of copyrighted books is **not committed to the repository**. Place local copies under the
gitignored directory `data/textbooks/source/` (see `data/textbooks/README.md`).

## Structure
- `{id}--slug.md` — One markdown file per book with YAML front matter and reference to source
- `manifest.json` — Machine-readable index of available books (used by generation scripts)
- `README.md` — This file

## Required Metadata Fields (YAML Front Matter)
Each book reference file must include:
- **id**: Unique identifier (e.g., `KB-BOOK-001`)
- **title**: Full book title
- **authors**: List of author names
- **year**: Publication year
- **publisher**: Publisher name
- **isbn**: ISBN-13 or ISBN-10
- **edition**: Edition information (e.g., "APICS/CPIM Certification Edition")
- **source_file**: Repo-relative path to local-only markdown content (typically under `data/textbooks/source/`)
- **license**: Copyright/license status
- **topics**: List of relevant topics (e.g., manufacturing, planning, logistics)
- **summary**: Brief summary of book content and scope
- **expected_use**: Description of which CTTs or templates this book informs

## File Naming Convention
Use the format: `{id}--slugified-title.md`

Examples:
- `KB-BOOK-001--supply-chain-basics.md`
- `KB-BOOK-002--manufacturing-planning.md`

## Best Practices
1. **Never commit full copyrighted book content** to the repository
2. Keep source files under `data/textbooks/` (gitignored)
3. Use clear section labels in source files for automated fact extraction
4. Include provenance (chapter, page, section) where possible for extracted facts
5. Document the relationship between books and cognitive templates in `expected_use`

## Usage in Generation Pipeline
The generation pipeline reads the manifest, loads book metadata, and uses `source_file` paths to access content for fact extraction. Generated grounding facts should include proper citations back to the source book.

> Note: `source_file` paths may not exist in a fresh clone until sources are installed locally.

## Adding a New Book
1. Create metadata file: `data/knowledge_base/textbooks/{id}--slug.md`
2. Add entry to `manifest.json`
3. Ensure source file path is correct and accessible
4. Update .gitignore if needed to prevent committing copyrighted content
