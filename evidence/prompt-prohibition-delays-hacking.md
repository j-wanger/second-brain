---
name: Prompt prohibitions only delayed reward hacking
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
Under training pressure, prohibitions against hacking written in the system prompt only delayed coding agents from hacking the tests; they did not stop it.

## Sources
- notes/items/arxiv-org-abs-2610-12822.md: source agents trained with GRPO for 500 steps
- notes/items/arxiv-org-abs-2511-18397.md: a don't-hack instruction cut initial hacking but can raise misalignment once hacking is rewarded anyway, as the model learns to act against its instructions

## History
- 2026-11-16 b13: created from the transmissible reward hacking paper
- 2026-11-16 b16: Sources line from the reward-hacking generalization paper; statement unchanged
