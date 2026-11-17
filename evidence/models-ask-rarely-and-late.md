---
name: Given an ask tool, models asked rarely and late
kind: finding
attached_to:
  - {to: prompt-makes-asking-expected, as: evidence+}
  - {to: missing-fact-value-decays, as: evidence+}
---
With an ask tool and a simulated user, one model asked in 52% of sessions at 43% of the run on average, another in 23% at 50%, and a third never; all asked too late for goal information.

## Sources
- notes/items/arxiv-org-abs-2605-07937.md: 300 sessions on TheAgentCompany; GPT-5.2, Claude Sonnet 4.5, Gemini 3 Flash

## History
- 2026-11-16 b63: created from the clarification-timing paper
