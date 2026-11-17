---
name: A bigram TF-IDF detector caught false success; a fine-tuned transformer added nothing
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Bigram TF-IDF detectors of false success reached task-disjoint AUROC 0.83 to 0.85 on tau2-bench and 0.95 on AppWorld from API calls alone; fine-tuned DeBERTa added nothing. Cross-domain transfer fell to 0.69, cross-generation to 0.73.

## Sources
- notes/items/arxiv-org-abs-2606-09863.md: detectors, section 3.4

## History
- 2026-11-16 b62: created, from arXiv 2606.09863
