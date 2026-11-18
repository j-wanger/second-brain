---
name: Cheap heuristics run first and feed an observer model
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run cheap heuristics first: 3 or more identical errors in the last 10 model calls for a loop, or a sensitive-file read then network activity for exfiltration; give their findings to an observer model scoring threat 1-5.

## Sources
- sources/repos/eunomia-bpf__agentsight.md: script/llm_semantic_analyzer.py

## History
- 2026-11-17 b124: created from the AgentSight repo study
