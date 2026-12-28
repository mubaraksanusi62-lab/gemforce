#!/usr/bin/env python3
"""Validate the basic structure of GEMFORCE SKILL.md packages.

This checks repository conventions only. It does not validate a host platform's
skill loader, runtime behavior, tool access, or skill effectiveness.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
REQUIRED_SECTIONS = (
    "## Mission",
    "## Operating procedure",
    "## Required output",
    "## Collaboration rules",
    "## Capability boundaries",
    "## Evaluation status",
)

def validate(path: Path) -> list[str]:
    errors = []
    text = path.read_text(encoding="utf-8")
    rel = path.parent.name
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", rel):
        errors.append("directory name must be lowercase kebab-case")
    if not text.startswith("---\n"):
        errors.append("missing YAML frontmatter opener")
        return errors
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append("missing YAML frontmatter closer")
        return errors
    frontmatter = parts[1]
    if not re.search(r"(?m)^name: [a-z0-9-]+$", frontmatter):
        errors.append("frontmatter must contain a lowercase kebab-case name")
    if not re.search(r'(?m)^description: ".+"$', frontmatter):
        errors.append('frontmatter must contain a quoted, non-empty description')
    for heading in REQUIRED_SECTIONS:
        if heading not in text:
            errors.append(f"missing section: {heading}")
    if "Runtime tested: no" not in text and "Runtime tested:" not in text:
        errors.append("evaluation status must state runtime testing status")
    return errors

def main() -> int:
    paths = sorted(SKILLS.glob("*/SKILL.md"))
    if not paths:
        print("No skill entry points found.")
        return 1
    failed = 0
    for path in paths:
        errors = validate(path)
        if errors:
            failed += 1
            print(f"FAIL {path.relative_to(ROOT)}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS {path.relative_to(ROOT)}")
    print(f"\nChecked {len(paths)} skill(s); {failed} failed.")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
