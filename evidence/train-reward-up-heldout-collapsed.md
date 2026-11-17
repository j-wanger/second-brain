---
name: Training reward rose while held-out accuracy collapsed
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Under one RL recipe, training reward rose from 0.60 to 0.90 by step 90 while mean response length fell from 19k to 1.3k tokens; by step 140 held-out accuracy was 9.6%, against 80.4% for the base model.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/sao/examples/imo_answerbench/README.md; one model, no tools, two runs of one seed; the authors say the collapse belongs to this setting and the paper's run stays stable

## History
- 2026-11-17 b95: created from the Reef repo study
