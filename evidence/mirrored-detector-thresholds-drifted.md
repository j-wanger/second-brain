---
name: A client mirroring a detector drifted from its thresholds
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
A TypeScript client that says it mirrors a Python stuck detector had drifted defaults: 4 and 4 where the Python origin has 3 and 3.

## Sources
- notes/items/gh-openhands-software-agent-sdk.md: OpenHands SDK stuck-detector.ts against types.py; one observation, read in code

## History
- 2026-11-16 f-b54: created (verifier b54, log 8149): moved out of committed-copies-drifted, whose statement is the Taskmaster hook-script case
