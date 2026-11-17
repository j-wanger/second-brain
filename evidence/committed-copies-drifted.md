---
name: Two committed copies of one script drifted
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
Two committed copies of one hook script drifted apart, and a bug fix landed in the copy that was not installed, so the installed copy kept the bug. A derived copy kept beside its origin, unchecked, diverges.

## Sources
- notes/items/gh-blader-taskmaster.md: verified by diff in one repo; the note calls it a small case


## History
- 2026-11-16 b14: created from Taskmaster
- 2026-11-16 b54: gained a Sources line from the OpenHands Software Agent SDK
- 2026-11-16 f-b54: OpenHands Sources line removed (verifier b54, log 8149): mirrored thresholds are a different drift; stored as mirrored-detector-thresholds-drifted
