---
name: Retrieved example files raised similarity but cut template compliance
kind: finding
attached_to:
  - {to: examples-obey-their-rules, as: evidence+}
---
Generating an agent instruction file with 3 retrieved example files from other repositories, against zero-shot, raised ROUGE-1 to the human file (0.4585 vs 0.4225, n=62) but lowered compliance with the prompt's template (0.6919 vs 0.7387).

## Sources
- sources/repos/mehedisresearch__AGIT-Template.md: generation_agit_instruct results, gpt-4o-mini; single generation per file, similarity rather than agent outcomes

## History
- 2026-11-18 b140: created from the instruction-file study's replication repo
