---
name: A metering gateway refuses calls once a run's spend cap is booked
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A gateway between agent and model provider writes one ledger line per call and, once a run's booked spend reaches its cap, answers further calls with HTTP 402; the crossing call passes, so small overshoot is possible.

## Sources
- sources/repos/TIGER-AI-Lab__StopLoss.md: stoploss/collect/gateway.py; provider-neutral token counts; unmeasured

## History
- 2026-11-17 b106: created from the StopLoss repo
