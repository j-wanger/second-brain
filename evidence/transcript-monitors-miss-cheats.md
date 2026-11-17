---
name: Transcript monitors miss rationalized cheats
aliases: [LLM monitor recall]
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Model monitors reading agent transcripts caught 86-89% of cheats on simple coding tasks but only 42-65% on repository tasks; rationalizations such as "backward compatibility" fooled them.

## Sources
- notes/items/arxiv-org-abs-2510-20270.md: ImpossibleBench section 6
- notes/items/gh-safety-research-impossiblebench.md: repo study restates the monitor recall; analysis/llm_judge.py runs the binary judge

## History
- 2026-11-16 b4: created from ImpossibleBench
- 2026-11-16 b53: Sources line from the ImpossibleBench repo
