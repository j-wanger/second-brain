---
name: Compact in three passes, with a fresh agent asking what the summary misses
kind: technique
attached_to:
  - {to: compaction-carries-the-next-action, as: technique}
---
When free context falls below a threshold, one subagent summarizes, a fresh-context subagent reads the task, summary and screen and asks what the summary misses, and a full-context subagent answers; the handoff replaces the chat history.

## Sources
- sources/repos/harbor-framework__harbor.md: Terminus-2 terminus_2.py, threshold 8000 free tokens; unmeasured

## History
- 2026-11-17 b130: created from the Harbor repo study
- 2026-11-17 f-b130: moved from persist-state-before-context-loss to the new idea check-compaction-summary-for-gaps (verifier b130, log 17953): that idea is about writing state to durable storage, not auditing a summary
