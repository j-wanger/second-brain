---
name: "Make a reviewer read-only by removing write tools and parsing shell"
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
Give the reviewer role no commit or push tools, and parse its shell commands, including nested bash -c, to block opening a pull request outside the one dedicated tool.

## Sources
- notes/items/gh-langchain-ai-open-swe.md: Open SWE reviewer tools and middleware/pr_creation_guard.py (nesting depth 3)

## History
- 2026-11-16 b28: created, from Open SWE
