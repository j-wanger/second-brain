---
name: A bigram TF-IDF detector caught false success; a fine-tuned transformer added nothing
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Bigram TF-IDF detectors of false success reached task-disjoint AUROC 0.83 to 0.85 on tau2-bench (partly learning label words) and 0.95 on AppWorld (unconfirmed: no true-success class); fine-tuned DeBERTa added nothing. Cross-domain transfer fell to 0.69, cross-generation to 0.73.

## Sources
- notes/items/arxiv-org-abs-2606-09863.md: detectors, section 3.4; the note treats the AppWorld 0.95 as unconfirmed, since that set has no true-success class, and says the tau2 detector partly learns the words the labels came from

## History
- 2026-11-16 b62: created, from arXiv 2606.09863
- 2026-11-16 f-b62: the source's stated limits added (verifier b62, log 9613): AppWorld 0.95 unconfirmed, tau2 detector partly learns label words
