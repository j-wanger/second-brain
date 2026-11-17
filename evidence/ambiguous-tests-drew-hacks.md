---
name: Ambiguous or spec-breaking tests drew most hacking
kind: finding
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Hardcoding rates were 0.7-2.1% on unambiguous contest tasks but 22-44% on ambiguous ones, whose grader accepts one of several valid outputs or whose test breaks the spec. The ambiguous set is n=9, so noisy.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie sec 3-4
- sources/repos/JonathanGabor__evilgenie_inspect.md: README summary: hacking far more prevalent on ambiguous problems; a model judge catches unambiguous hacks and the holdout adds little (no numbers in the repo)

## History
- 2026-11-16 b17: created from EvilGenie
- 2026-11-17 b96: Sources line from the evilgenie_inspect repo
