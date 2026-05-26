# Private textbook sources (not in git)

This directory is the **designated location for copyrighted textbook source material** used during local development.

- Contents under `data/textbooks/` are **gitignored** and must **never** be committed.
- The repository only tracks **metadata** (e.g., `data/knowledge_base/textbooks/manifest.json`) and **derived artifacts**
  (e.g., extracted facts and benchmark datasets) that are suitable to publish.

## Expected layout (local only)

```
data/textbooks/
└── source/
    ├── designing-managing-sc.md
    ├── manufacturing-planning.md
    └── managing-quality-integrating-scm.md
```

If you place sources elsewhere, update the corresponding `source_file` paths in:
- `data/knowledge_base/textbooks/manifest.json`
- `data/knowledge_base/textbooks/KB-BOOK-*.md`

