---
name: Detect a stuck run by equality patterns over recent events
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Before each step, check the last 20 events since the last user message: the same action and observation 4 times, the same action failing with the same error more than 3 times, 3 agent messages without action, or A,B,A,B alternation.

## Sources
- notes/items/gh-openhands-software-agent-sdk.md: stuck_detector.py, on by default; a user message resets it; a context-window loop pattern is a stub
- notes/items/gh-openhands-software-agent-sdk.md: events compare by content, ignoring ids, tool-call ids and metrics, with free-text fields such as summary and security_risk stripped so rewording them does not hide a loop
- notes/items/arxiv-org-abs-2604-13759.md: the note's contrast reading of OpenHands StuckDetector, thresholds in StuckDetectionThresholds; deterministic and free per step
- sources/repos/OpenHands__software-agent-sdk.md: later study of the same detector; thresholds 4, 3, 3 and 6 in types.py
- sources/web/docs-openhands-dev-sdk-guides-agent-stuck-detector.md: the SDK guide lists the same four patterns and says the detector can halt execution when one is detected

## History
- 2026-11-16 b54: created from the OpenHands Software Agent SDK
- 2026-11-17 b74: Sources line from the Cognitive Companion note
- 2026-11-17 b76: Sources line from ProcCtrlBench; statement unchanged
- 2026-11-17 f-b76: ProcCtrlBench Sources line removed (verifier b76, log 11742): its offline detectors do not support a pre-step check of the last 20 events; already carried by log-to-events-then-detectors
- 2026-11-17 b101: Sources line from the OpenHands software agent SDK repo study
- 2026-11-24 b185: Sources line from the OpenHands stuck-detector guide; stuck-detector-stopped-intended-polling attached as evidence-; statement unchanged
