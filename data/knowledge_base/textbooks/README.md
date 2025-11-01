# Textbooks (Markdown)

## Purpose
Store canonical textbook sources used as static grounding for benchmark generation. The full content of copyrighted books is **not committed to the repository** (see `.gitignore`). Instead, metadata files with YAML front matter reference the location of the source material.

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
- **source_file**: Absolute path or relative path to the actual markdown content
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
2. Keep source files in a separate, private location (not tracked by git)
3. Use clear section labels in source files for automated fact extraction
4. Include provenance (chapter, page, section) where possible for extracted facts
5. Document the relationship between books and cognitive templates in `expected_use`

## Usage in Generation Pipeline
The generation pipeline reads the manifest, loads book metadata, and uses `source_file` paths to access content for fact extraction. Generated grounding facts should include proper citations back to the source book.

## Adding a New Book
1. Create metadata file: `data/knowledge_base/textbooks/{id}--slug.md`
2. Add entry to `manifest.json`
3. Ensure source file path is correct and accessible
4. Update .gitignore if needed to prevent committing copyrighted content
