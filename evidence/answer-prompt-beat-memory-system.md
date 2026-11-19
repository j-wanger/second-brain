---
name: The memory system's answer prompt, not its memory, explained its score
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: memory-must-beat-raw-history, as: evidence+}
---
Given the whole conversation and a memory system's chain-of-thought answer prompt, gpt-4.1-mini scored 92.62%, higher than the memory system itself.

## Sources
- notes/items/dev-to-penfieldlabs-we-audited-locomo-64-of-the-answer-key-is-wrong-and-the-judg.md: LoCoMo audit fc-baseline/; vendor authors
- sources/repos/dial481__locomo-audit.md: repo study: 92.62% against the published 92.32%; the answer prompt alone moved accuracy 10.67 points (81.95% vs 92.62%) with the same model and context; 3 runs per configuration

## History
- 2026-11-16 b20: created from the LoCoMo audit post
- 2026-11-17 b121: Sources line from the locomo-audit repo study
- 2026-11-19 b168: attached to memory-must-beat-raw-history as evidence+ (promotion pass): the whole conversation with the system's answer prompt scored above the memory system
