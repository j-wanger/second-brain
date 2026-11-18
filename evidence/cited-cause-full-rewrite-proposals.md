---
name: Proposals cite episode and step, one cause per loss
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
A reflective proposer writes several distinct full-rewrite candidates; every claim cites an episode and step, each loss gets one structural cause, and each candidate states its predicted direction.

## Sources
- notes/items/arxiv-org-abs-2609-37725.md: clm_icl/proposer_prompt.md; contrastive notes from train runs, candidates run on dev tasks
- sources/repos/facebookresearch__context-language-models.md: the proposer prompt says cite the step or drop the lever; propose.py drops candidates whose text matches no episode or step citation

## History
- 2026-11-16 b30: created from Context Language Models
- 2026-11-17 b125: Sources line added from the Context Language Models repo study
