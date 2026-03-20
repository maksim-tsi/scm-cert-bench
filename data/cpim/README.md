# Private CPIM source manuals (not in git)

This directory is the **designated location for copyrighted CPIM/ASCM/APICS source manuals** used during local development.

- Contents under `data/cpim/` are **gitignored** and must **never** be committed.
- The repository only tracks **metadata** and **derived artifacts** (e.g., extracted facts, benchmark datasets).

## Expected layout (local only)

```
data/cpim/
└── source/
    ├── cpim-part-1.md
    ├── cpim-part-2-1.md
    └── cpim-part-2-2.md
```

Update `source_file` in `data/knowledge_base/cpim/KB-CPIM-*.md` if you change this layout.

