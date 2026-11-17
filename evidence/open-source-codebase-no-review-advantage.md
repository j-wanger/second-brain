---
name: A codebase likely seen in pretraining gave no review-comment advantage
kind: finding
attached_to:
  - {to: pretraining-familiarity-need-not-help, as: evidence+}
---
Generated review comments on an open-source codebase likely in pretraining data were no better received than on a closed one (p from .279 to .986).

## Sources
- notes/items/arxiv-org-abs-2411-07091.md: RevMate: Mozilla (open) versus Ubisoft (closed)

## History
- 2026-11-16 b62: created, from the RevMate user study; a case where training exposure did not show in the outcome
- 2026-11-16 f-b62: dropped (verifier b62, log 9509): review comments on live, new patches cannot have been memorised, so codebase familiarity giving no advantage does not bear on benchmark-contamination; no other idea fits
- 2026-11-17 f-fix-b63: restored and attached to the new idea pretraining-familiarity-need-not-help as evidence+ (verifier fix-b63, log 10378): a measured finding dropped with a 'no idea covers' store_gap makes the outcome new
