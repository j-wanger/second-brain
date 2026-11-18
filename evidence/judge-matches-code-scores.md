---
name: "Let the model judge only match items; code computes the score"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A model maps each predicted test item to at most one gold item and does nothing else; code computes coverage, precision and recall. Agreement with human matching was Kendall tau 0.785 on 20 apps.

## Sources
- notes/items/arxiv-org-abs-2603-25226.md: eval/scoring.py, match_item.py, Table 4

## History
- 2026-11-16 b55: created, from the WebTestBench paper note
- 2026-11-17 b125: Sources line added from the WebTestBench repo study
- 2026-11-17 f-b125: verifier b125 (log 17412): WebTestBench repo Sources line removed; the paper line already cites eval/scoring.py and match_item.py
