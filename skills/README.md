# Skills

This directory contains specialist AI skill packages.

Each skill should live in its own lowercase kebab-case directory and provide a `SKILL.md` entry point. Supporting files should be local to that skill unless they are intentionally shared.

Suggested package layout:

```text
skill-name/
├── SKILL.md
├── README.md
├── SOURCES.md
└── references/
```

Only include files that the skill actually needs. Record platform assumptions, required tools, limitations, provenance, and evaluation status. Imported packages remain marked as imported until reviewed.
