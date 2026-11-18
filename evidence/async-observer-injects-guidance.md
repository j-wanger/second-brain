---
name: An async observer classifies the run and injects category guidance
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Every k steps, fire an asynchronous model call that classifies the trajectory against a misbehavior taxonomy; after any agent action whose observer result is ready, inject that category's DOs and DON'Ts as a hidden system reminder, never blocking the loop.

## Sources
- notes/items/arxiv-org-abs-2602-17037.md: Wink sections 3.1-3.3, k=5 in the shadow run
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: pi-mast-steer every third turn asks a classifier five yes/no MAST questions on the recent transcript; a mode over threshold appends one note, fires once, re-arms below threshold; shadow mode only logs
- sources/repos/dbreunig__pi-mast-steer.md: repo study: after every third completed turn, five yes/no failure-mode questions; a mode at or above its calibrated threshold appends a corrective note; never before the second turn

## History
- 2026-11-16 b50: created from Wink
- 2026-11-16 b53: Sources line from pi-mast-steer via Breunig's post
- 2026-11-16 b67: Sources line from the SICA paper
- 2026-11-17 f-b67: SICA Sources line removed (verifier b67, log 10440): its timed overseer classifies nothing and can cancel the agent, so it shares the topic, not the statement; re-placed as an Implementations line on enforce-advice-at-action-points
- 2026-11-17 b121: Sources line from the pi-mast-steer repo study
