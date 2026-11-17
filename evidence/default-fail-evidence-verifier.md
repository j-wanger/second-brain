---
name: Completion verifier where every evidence item fails by default
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Check completion by evidence items: artifact missing, content wrong (recomputed from inputs), required step absent from the tool log, forbidden side effect. Every item fails by default, a check that throws fails, and the agent's claim counts for nothing.

## Sources
- notes/items/gh-qin-sor-agent-context-lab.md: agent-context-lab harness/verifier.py, items tagged A to D
- sources/repos/Qin-sor__agent-context-lab.md: harness/verifier.py and agent.py; gaps labelled A to D are fed back, with up to 2 rejections

## History
- 2026-11-16 b32: created from agent-context-lab
- 2026-11-17 b102: Sources line from the agent-context-lab repo note (sources/repos path)
