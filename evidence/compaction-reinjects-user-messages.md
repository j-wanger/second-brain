---
name: "Re-inject the user's own earlier messages after compaction"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When compacting context, re-inject the user's earlier messages verbatim in the new context, so their goals survive the reset rather than only a summary of them.

## Sources
- notes/items/arxiv-org-abs-2609-00006.md: Mistral Vibe's compaction envelope, section 9.5; unmeasured
- notes/items/arxiv-org-abs-2610-02163.md: after compact() the agent sees the original task verbatim, then the model-written summary (objective, conclusions, modified files, verification status, next action), then recent turns

## History
- 2026-11-16 b33: created from the Harness Engineering source study
- 2026-11-16 b65: Sources line from the AutoCompact paper
