---
name: Developers stop and restart a drifting agent rather than redirect it
kind: finding
attached_to:
  - {to: reset-context-to-break-fixation, as: evidence+}
---
Interviewed developers rarely watched agent runs live; they used run length or turn count as drift cues, and since redirecting a drifting agent mid-run rarely worked, they stopped it, fixed the prompt and restarted.

## Sources
- notes/items/arxiv-org-abs-2606-05391.md: 17 interviews, mostly one company, well-resourced users, small delegated tasks; qualitative

## History
- 2026-11-17 b84: created from the human oversight interview study
