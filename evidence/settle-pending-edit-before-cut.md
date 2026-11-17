---
name: Let the pending edit settle before cutting a run
kind: technique
attached_to:
  - {to: spend-before-the-run, as: technique}
---
After a stop alarm, cut the run only after its first edit at or after the alarm and then five edit-free steps, so the saved diff holds settled work.

## Sources
- notes/items/arxiv-org-abs-2608-03222.md: Fail-Fast, Restart-Smart Section 3.2
- notes/items/arxiv-org-abs-2608-03222.md: cutting immediately at the alarm, without the settle wait, gave worse overlays (Table 6)

## History
- 2026-11-16 b51: created from Fail-Fast, Restart-Smart
