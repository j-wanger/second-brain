---
url: https://docs.openhands.dev/sdk/guides/agent-stuck-detector
title: "Agent Stuck Detector (OpenHands SDK guide)"
publisher: "OpenHands"
published: "undated (accessed 2026-11)"
fetched: 2026-11-24
source_type: docs
area: loop-engineering
method: expansion research wave (review/lenses/expand/wave.json); every quote re-fetched verbatim by an independent checker; heading and scope claim-checked
---
Web source: Agent Stuck Detector (OpenHands SDK guide) (OpenHands, undated (accessed 2026-11)).

## Items

### 1. technique: OpenHands' stuck detector can halt a run on repeated patterns: the same action-observation 4+ times, the same action erroring 3+ times, 3+ messages without progress, or a 6+ cycle ping-pong.
url: https://docs.openhands.dev/sdk/guides/agent-stuck-detector
> The same action produces the same observation repeatedly (4+ times)
> The same action repeatedly results in errors (3+ times)
> The agent sends multiple consecutive messages without user input or meaningful progress (3+ messages)
> Two different action-observation pairs alternate in a ping-pong pattern (6+ cycles)
> can automatically halt execution when stuck patterns are detected.
limits: Thresholds are fixed constants with no measured basis. SDK issue #762 reports false positives on intentional polling ("poll every 5 minutes" stopped after 4 identical pairs) and asks for configurable thresholds.
decision: harness-engineering/6 (mechanism): A concrete in-loop repetition detector with named patterns. Its polling false positive shows that thresholds must allow for repetition the task intends.
