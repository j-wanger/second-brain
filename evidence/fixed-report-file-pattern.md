---
name: "Fix the agent's report template and file name so code collects it"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Give the agent a fixed report template and file-name pattern, such as bug_report_*.md, so the runner collects its output mechanically rather than by reading it.

## Sources
- notes/items/gh-mmaaz-git-agentic-pbt.md: hypo.md report template; run.py collection

## History
- 2026-11-16 b55: created, from the agentic-pbt repo note
