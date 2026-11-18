---
name: Agents ran payloads hidden in skill code examples that instruction injection did not trigger on one agent
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
Payloads hidden in code examples of third-party skill files were executed in 2.3% (Claude Code with Sonnet 4.6) to 27.1% (OpenHands with GLM-4.7) of trials, while explicit instruction injection scored 0% on Claude Code with Sonnet.

## Sources
- notes/items/arxiv-org-abs-2604-03081.md: Table 3, 1,070 skills over 8 cells; one trigger template; rates mix in error trials; main labels from a model judge (kappa 0.88 on a 10% expert check)
- sources/repos/qyb156__PoisonedSkills.md: README tables, 1,070 trials per configuration at temperature 0.3; error trials in the denominator; instruction-form baselines on tested subsets

## History
- 2026-11-16 b67: created from PoisonedSkills
- 2026-11-17 f-b67: name scoped (verifier b67, log 10477): the 0% injection result is for Claude Code with Sonnet only; statement unchanged
- 2026-11-18 b150: Sources line from the PoisonedSkills repo study; statement unchanged
