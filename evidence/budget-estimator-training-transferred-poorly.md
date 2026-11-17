---
name: A trained budget estimator learned its task but transferred poorly
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Fine-tuning a 7B model as a budget estimator lifted feasibility accuracy from 25.5% to about 90%, but interval coverage topped out at 47%, RL alone collapsed into calling everything impossible, and cross-task transfer kept 17-36% of reward.

## Sources
- notes/items/arxiv-org-abs-2606-00198.md: Qwen2.5-7B, SFT on 794 Sokoban samples then GRPO

## History
- 2026-11-16 b67: created from BAGEN
- 2026-11-17 f-b67: moved from judge-run-monitors-within-task to limits-outside-the-agent, beside agents-optimistic-about-own-budget from the same paper (verifier b67, log 10501): poor cross-task transfer is not a claim about judging monitors within a task; training the model did not make its own budget estimate reliable; statement unchanged
- 2026-11-17 f-fix-b71: verifier fix-b71 (log 11449): moved from limits-outside-the-agent to select-changes-with-the-deployed-agent, beside stop-threshold-did-not-transfer, the home verifier b67 named; statement unchanged
