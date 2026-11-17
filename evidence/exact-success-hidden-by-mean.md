---
name: A mean partial-credit score hid an exact-success drop
kind: finding
attached_to:
  - {to: search-on-denser-proxy, as: evidence-}
---
On WebShop one memory averaged a partial-credit score of 15.4 against a 15.1 baseline, yet reached exact success in 4 tries on 2% of tasks against 16%; four samples roughly doubled pass rates without changing the ranking.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: webshop pass@4 analysis; gpt-5.4-mini, temperature 1.0, n=50; the file's separate expel conclusion was retracted

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
- 2026-11-17 f-b92: reattached from report-repeat-success to search-on-denser-proxy (verifier b92, log 13661): pass@4 is any-of-four success, not all-k reliability; the finding is a partial-credit mean hiding a strict-metric drop, which is why the strict metric is scored at the end
- 2026-11-17 f-fix-b95: evidence+ changed to evidence- on search-on-denser-proxy (verifier fix-b95, log 14311): the denser partial-credit score moved up while exact success fell 16% to 2%, a proxy pointing the wrong way, as the store records other misaligned-proxy findings
