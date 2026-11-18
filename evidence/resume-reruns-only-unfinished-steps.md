---
name: Key finished steps' outputs by a deterministic id so resume reruns only unfinished steps
kind: technique
attached_to:
  - {to: spend-before-the-run, as: technique}
---
When one step finishes while another fails or pauses, save its output under a deterministic id from the checkpoint and step path; resume restores it and reruns only unfinished steps. Key stored resume answers by id, not call order.

## Sources
- notes/items/gh-langchain-ai-langgraph.md: LangGraph pending writes keyed by a hash of checkpoint id and task path (read in code, not run); its order-matched interrupt answers bind wrongly after a code change, so the note keys answers by id
- sources/repos/langchain-ai__langgraph.md: types.py; on resume after an interrupt the whole node re-executes, and resume values bind to interrupts by their order in the node (the case to avoid); unmeasured

## History
- 2026-11-17 f-b68: created (verifier b68, log 10584): LangGraph's mechanism, moved from the Sources of stop-reuse-at-first-input-mismatch, whose stop-at-mismatch statement it does not support
- 2026-11-18 b137: Sources line from the langgraph repo study
