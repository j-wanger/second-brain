---
name: "One headless agent per module, skipping finished ones"
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
Run one headless agent per module in parallel with a narrow tool allowlist, and skip modules already done so a rerun resumes for free.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: run.py, up to 20 workers, --allowedTools
- notes/items/gh-mmaaz-git-agentic-pbt.md: run.py wipes each worker folder after a call, logs the JSON result, appends call_mappings.jsonl, and skips tested modules

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 b55: Sources line added, from the agentic-pbt repo note
