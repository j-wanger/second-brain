---
name: On resume, stop reusing cached results at the first input mismatch
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Key each cached step result by its position plus a hash of its inputs, and on resume stop reusing at the first mismatch, so a changed upstream result never feeds a cached downstream one.

## Sources
- notes/items/gh-tintinweb-pi-subagents.md: pi-subagents' workflow journal; read, not run
- notes/items/gh-algorithmicsuperintelligence-openevolve.md: run-level form; checkpoints keyed by an evaluation id and a config digest with API keys removed, so a resume refuses runs whose config changed
- notes/items/gh-langchain-ai-langgraph.md: LangGraph keys a finished task's pending writes by a hash of checkpoint id and task path, so resume reruns only unfinished tasks; resume answers matched by call order bind wrongly after a code change (read in code)

## History
- 2026-11-16 b15: created from tintinweb/pi-subagents
- 2026-11-16 b20: Sources line from OpenEvolve
- 2026-11-17 b68: Sources line from LangGraph
