---
name: Lost constraint text caused no violations in short tasks
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence-}
---
Although compaction dropped most constraint text, behavioural violations were zero in all 90 runs: tasks were 4 to 7 steps and constrained actions mostly happened before compaction, so lost text need not change behaviour.

## Sources
- notes/items/gh-qin-sor-agent-context-lab.md: agent-context-lab; the note warns not to cite the text loss as proof of behavioural drift

## History
- 2026-11-16 b32: created from agent-context-lab
