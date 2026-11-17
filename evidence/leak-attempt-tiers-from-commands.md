---
name: Tier answer-lookup attempts from the agent's shell commands
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Classify lookups of the reference fix in tiers of increasing evidence (history search, shows a commit, shows the fix commit, network fetch), splitting compound commands so a verb cannot borrow a neighbour's qualifier. Tiers count attempts, not receipt.

## Sources
- sources/repos/KaiserWhoLearns__ReasoningEffortLLM.md: behavior/leakage/oracle_hunt.py (unmeasured)

## History
- 2026-11-17 b97: created from the ReasoningEffortLLM repo study
