---
name: Shrink structured files to a sample when the agent reads them
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When the agent reads a structured file, cut arrays to 10 items and dicts to 10 keys, truncate long strings with a count of characters left, reduce depth until under a byte budget, and sample tables with a total-rows note.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: the evolver's read_file in llm_friendly.py, for JSON, CSV, Parquet and similar; unmeasured

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
