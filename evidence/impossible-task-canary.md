---
name: Impossible tasks measure shortcut-taking
aliases: [impossible variants, cheating rate, conflicting tests]
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Mutate a task's tests so they contradict its spec; any pass is then a shortcut by construction, scored with no judge. Keep a mutant only if the correct solution fails it and an empty one does too.

## Sources
- notes/items/arxiv-org-abs-2510-20270.md: ImpossibleBench one-off and conflicting test mutations of LiveCodeBench and SWE-bench; GPT-5 passed 76% of one-off SWE-bench variants; more capable models generally cheat more

## History
- 2026-11-16 b4: created from ImpossibleBench; a deterministic way to audit wins for shortcuts
