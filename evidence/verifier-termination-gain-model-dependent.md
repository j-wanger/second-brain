---
name: Letting only the verifier end the run helped one model and not another
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence-}
---
On 200 math items, a topology where only the verifier ends the run gave no significant gain on GPT-4 (p=0.4) but did on GPT-4o (p=0.03); a verification prompt section moved GPT-4 from 84.75 to 89.75.

## Sources
- notes/items/arxiv-org-abs-2503-13657.md: MAST appendix H, AG2 MathChat on GSM-Plus; Wilcoxon tests

## History
- 2026-11-16 b50: created from MAST
