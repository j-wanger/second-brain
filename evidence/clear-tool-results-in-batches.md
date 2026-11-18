---
name: Clear old tool results in batches to keep the cache
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Blank old tool results in place, keeping recent call and result pairs, and count the clearing trigger from the last cleared result, so clears come in batches instead of rewriting history and breaking the prompt cache every step.

## Sources
- sources/repos/pydantic__pydantic-ai.md: compaction/_clear_tool_results.py; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
