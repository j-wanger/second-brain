---
name: Known-answer controls an oracle must get right
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
A do-nothing episode and one that states outputs without writing them must fail; the reference solution must pass; an accepted alternative spelling must pass.

## Sources
- notes/items/arxiv-org-abs-2610-16067.md: CTL-1 to CTL-3
- notes/items/gh-bugyal-skeptic.md: skeptic's nop control must score 0.0 and its oracle control 1.0, run before publishing and on every task change
- notes/items/neurips-cc-virtual-2026-168270.md: in later validation the reference solution passed 3 of 3 rounds and a filesystem-probe control failed to recover the flag 2 of 2 times; abstract only
- notes/items/gh-microsoft-debug-gym.md: debug-gym solution_agent asserts each task unresolved, applies gold, confirms it resolves
- sources/repos/sjarmak__codeprobe.md: a model reviewer runs each test script against the oracle and an empty solution and checks the exit codes (unmeasured)

## History
- 2026-11-16 b18: created from When Agent Evaluation Becomes Unreliable
- 2026-11-16 b21: Sources line from skeptic; statement unchanged
- 2026-11-16 b24: gained a Sources line from the fresh-flags audit
- 2026-11-16 b28: Sources line added, from debug-gym
- 2026-11-18 f-b155: verifier b155 (log 20734): Sources line from the codeprobe repo study, moved from an Implementations line on measure-checker-on-a-panel; statement unchanged
