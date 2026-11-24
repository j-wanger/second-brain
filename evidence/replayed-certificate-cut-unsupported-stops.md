---
name: On synthetic tasks, Evidence-Carrying Termination cut premature unsupported terminations to 0/66 from 40/66
kind: finding
attached_to:
  - {to: completion-needs-replayed-certificate, as: evidence+}
---
On fully synthetic tasks in a single-author study, Evidence-Carrying Termination produced 0/66 premature unsupported terminations versus 40/66 for a baseline controller, with supported completion 97/132 versus 92/132.

## Sources
- sources/web/arxiv-2608-23623.md: 48 fully synthetic tasks; "supported" means support within the recorded trace, not external truth, so both counts measure trace support; overhead not given

## History
- 2026-11-24 b186: created from the Evidence-Carrying Termination paper
