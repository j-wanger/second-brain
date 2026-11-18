---
name: Pin the plain baselines among an optimizer's candidates
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
In random search over demo sets, make three candidates fixed baselines (zero-shot, labelled examples only, unshuffled bootstrap) and randomize the rest, so the search can return no optimization when a baseline wins on validation.

## Sources
- sources/repos/stanfordnlp__dspy.md: dspy/teleprompt/random_search.py and docs/docs/diving-deeper/bootstrap-fewshot-family.md (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
