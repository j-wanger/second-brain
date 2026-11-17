---
status: dropped
dropped_why: "verifier b84, log 12760: it measures comment volume against model-judged relevance, not whether findings were acted on, so it does not support checks-judged-by-action; no idea covers finding volume diluting attention (store_gap)"
name: More bot review comments per pull request went with weaker comments and slower resolution
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Across 7,416 bot comments on 4,532 agent pull requests, more comments per PR correlated with longer resolution (rho 0.19) and lower mean relevance (rho -0.20) and clarity (rho -0.19).

## Sources
- notes/items/arxiv-org-abs-2604-24450.md: MSR'26 mining study; correlational, no control for PR size or complexity, rho about 0.2 is weak, one dataset

## History
- 2026-11-17 b84: created from the reviewer-bot feedback study
- 2026-11-17 f-b84: dropped (verifier b84, log 12760): it measures comment count against model-judged relevance, not action on findings, and the source warns it cannot show many findings are noise; no idea covers finding volume diluting attention, and lint allows no unattached finding
