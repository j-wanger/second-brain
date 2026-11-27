---
name: Build the handoff summarizer's packet in code, bounded at the handoff
kind: technique
attached_to:
  - {to: score-resumption-after-handoff, as: technique}
---
Build a handoff summarizer's packet in code from what was available at the handoff, excluding later events. Event counts, clipping and patch handling are stated choices; mark omissions and keep needed detail.

## Sources
- sources/repos/anjilab__agent-handoff-debt.md: evidence_packet.py, MAX_EVENTS and MAX_EVENT_TEXT_CHARS; read in code, unmeasured

## History
- 2026-11-17 b113: created from the Handoff Debt repository
- 2026-11-27 evaluation closeout: statement revised per evaluation/9 (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md; review/evaluation-9-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
