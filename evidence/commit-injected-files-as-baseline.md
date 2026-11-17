---
name: Commit injected context files as the diff baseline
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Commit any context file the harness injects into the repository before the run, so it is part of the baseline and never shows in the agent's diff.

## Sources
- notes/items/arxiv-org-abs-2611-04367.md: src/run_claude.py

## History
- 2026-11-16 b59: created from the AGENTS.md wording paper
