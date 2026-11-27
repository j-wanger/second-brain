---
name: "Most replayed lessons showed no outcome change on a newer model, two never triggered"
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Replaying past failures on a newer model, three of four finished tasks never failed with or without their fix, two replays never reaching their trigger; one failure recurred, 3/3 without its lint check and 0/2 with it.

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: three runs per cell; the paper says 3/3 vs 0/2 gives Fisher p of about 0.1; two replays never reached their trigger
- sources/repos/avtak__divan.md: the repo's own write-up of the replay table; three runs per condition, one repository and owner

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures
- 2026-11-17 b115: Sources line from the divan repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
