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
- notes/items/arxiv-org-abs-2610-31778.md: appendOriginalPrompt re-appends the first user message after the summary as the original task; no result reported for it in the note
- sources/repos/METR__inspect-agents.md: METR inspect-agents re-appends the task instructions when no user message survives compaction, and disables provider-native compaction because it drops them
- sources/repos/aisa-group__compaction.md: optionally re-appends the first user message, the original task, verbatim after the summary (unmeasured)
- sources/repos/narumiruna__pi-extensions.md: a documented Codex revision keeps user messages newest-first, about 20,000 tokens, beside the summary (unmeasured)
- sources/repos/openai__codex.md: compact.rs keeps recent user messages verbatim, newest first, beside the summary (unmeasured)

## History
- 2026-11-16 b33: created from the Harness Engineering source study
- 2026-11-16 b65: Sources line from the AutoCompact paper
- 2026-11-17 f-b63: Sources line from the compaction-friendly benchmarks paper, moved from the dropped rival reappend-original-task-after-summary (verifier b63, log 9848)
- 2026-11-17 b98: Sources line from the METR inspect-agents repo study
- 2026-11-17 b111: Sources line from the aisa-group compaction fork repo study; statement unchanged
- 2026-11-18 b143: Sources line from the pi-extensions repo study
- 2026-11-18 b146: Sources line from the OpenAI Codex repo study
