---
name: Model step-level failure attribution is right a quarter to half the time
kind: finding
attached_to:
  - {to: label-first-unrecoverable-step, as: evidence-}
---
Across surveyed methods on Who&When, model step-level failure attribution ranged from about 25% (plain prompting) to 52% (CHIEF), and about 33% on TraceElephant; agent-level attribution was much higher.

## Sources
- notes/items/gh-icyfeather233-awesome-llm-agent-trajectory-analysis.md: survey Section 4.2.5; the authors say the studies are hard to compare fairly

## History
- 2026-11-16 b66: created from the trajectory-analysis survey; a limit on automating the labelling, beside critical-step-detection-weak
