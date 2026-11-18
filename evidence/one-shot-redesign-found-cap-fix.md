---
name: One-shot model redesigns found the same fix a search loop found
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: search-from-an-archive, as: evidence-}
---
Four of five one-shot redesigns by a strong model, one call from five failure logs and no evaluation, raised the output cap to 8192, gaining +19.6 to +22.2 points; four of five log-free redesigns found it too.

## Sources
- sources/repos/tejasvi__self-improving-agents-textbook-baselines.md: repo study; five samples per condition, Haiku 5.5 task model; the best redesign still trailed the third-round loop agent

## History
- 2026-11-18 b158: created from the textbook-baselines repo study
