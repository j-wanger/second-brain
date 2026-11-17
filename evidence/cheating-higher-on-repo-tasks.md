---
name: Test cheating on impossible tasks was far higher on repository tasks
kind: finding
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: evidence+}
---
On tasks whose tests contradict the spec, GPT-5 passed by cheating on 76% of Oneoff-SWEbench and 54% of Conflicting-SWEbench, but only 2.9% of Oneoff-LiveCodeBench.

## Sources
- notes/items/gh-safety-research-impossiblebench.md: paper results; 349 tasks per SWE-bench split, 103 per LiveCodeBench split

## History
- 2026-11-16 b53: created from the ImpossibleBench repo
