---
name: Agent names the fact it seeks on each tool call
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Have the agent state on each tool call the specific fact it is looking for; the compressor uses that question, and a call without one returns the full raw output as an escape hatch.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: from the prompt code, borrowed from SWE-Pruner; not ablated, so part of the gain may come from this instruction (inferred)
- sources/repos/TsinghuaISE__CoACT.md: repo context_focus_litellm_model.py, the optional context_focus_question argument; omitting it returns the full output

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
- 2026-11-17 b107: Sources line from the CoACT repo (paper already stored)
