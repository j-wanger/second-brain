---
name: Model detectors found the earliest critical step under half the time
kind: finding
attached_to:
  - {to: label-first-unrecoverable-step, as: evidence-}
---
A model detector found failed runs' earliest critical step 45% of the time, and step plus module plus error type 24.3%; weaker detector models fell to 4-16%, and counterfactual brute force and binary search scored 12% and 18.7%.

## Sources
- notes/items/arxiv-org-abs-2509-25370.md: AgentDebug Table 1 and Figure 7b, GPT-4.1 detector; labels have kappa 0.55

## History
- 2026-11-16 b50: created from AgentDebug
