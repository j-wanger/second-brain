---
name: Build the handoff summarizer's packet in code, bounded at the handoff
kind: technique
attached_to:
  - {to: score-resumption-after-handoff, as: technique}
---
Build the evidence packet a handoff summarizer reads in code: the last 80 events before the handoff point, each clipped to 1200 characters, patch text replaced by a placeholder, and no event after the handoff.

## Sources
- sources/repos/anjilab__agent-handoff-debt.md: evidence_packet.py, MAX_EVENTS and MAX_EVENT_TEXT_CHARS; read in code, unmeasured

## History
- 2026-11-17 b113: created from the Handoff Debt repository
