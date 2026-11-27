---
name: "One design keeps a vanished audit finding open"
kind: technique
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: technique}
---
One design records audit findings as append-only obligations; a finding missing from a later report is marked an unresolved disappearance rather than closed, since a vanished finding alone does not show a fix.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: tools/forensics_gate.py; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; a vanished finding is not a fixed one
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
