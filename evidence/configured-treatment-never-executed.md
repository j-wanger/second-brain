---
name: A configured treatment never ran, so the comparison measured nothing
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A lean-subagent treatment across four arms and about 200 trials produced zero subagent spawns, and one benchmark task ran 41 turns without calling the tool under test though it passed every static check.

## Sources
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: author-system illustrations; they show the treatment never entered the causal path, not that subagents are ineffective

## History
- 2026-11-18 b155: created from the engineering-reliable-coding-agents repo study
