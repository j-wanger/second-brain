---
name: Predicted test selection beat a same-size random pick
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Running the top 25% of targets ranked by a learned breakage predictor reached 85% recall against 56% for a random 25%; median breakage detection time fell from 107 to 37 minutes. Which recall criterion applies is unstated.

## Sources
- notes/items/research-google-pubs-speculative-testing-at-google-with-transition-prediction.md: ICST 2025, Section VI and Fig. 3; the conclusion says "on average", conflicting with the median in the results; Google scale

## History
- 2026-11-16 b40: created from Google's speculative testing paper
