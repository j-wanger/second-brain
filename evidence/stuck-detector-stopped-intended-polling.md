---
name: A fixed-threshold stuck detector stopped a run that was polling on purpose
kind: finding
attached_to:
  - {to: stuck-detector-equality-patterns, as: evidence-}
---
A reported false positive: a run told to poll every 5 minutes was stopped after 4 identical action-observation pairs, since the detector's thresholds are fixed constants; the report asks for configurable thresholds.

## Sources
- sources/web/docs-openhands-dev-sdk-guides-agent-stuck-detector.md: one issue report (SDK issue #762) cited in the note's limits; thresholds have no measured basis

## History
- 2026-11-24 b185: created from the OpenHands stuck-detector guide note
