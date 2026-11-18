---
name: "Detect compaction as a large drop near the peak that does not rebound"
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Infer a compaction from token counts alone: a step-to-step drop of at least 64k tokens, from at least 0.75 of the session's peak, with no rebound to 0.75 of the pre-drop level within the next 3 steps.

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/session/session_compaction_counts/analyze.py; thresholds are command-line defaults (unmeasured)

## History
- 2026-11-18 b162: created from the TraceLab repo study; a stricter trace rule than a plain ratio drop
