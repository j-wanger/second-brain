---
name: Lost constraint text caused no violations in short tasks
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence-}
---
Although compaction dropped most constraint text, behavioural violations were zero in all 90 runs: tasks were 4 to 7 steps and constrained actions mostly happened before compaction, so lost text need not change behaviour.

## Sources
- notes/items/gh-qin-sor-agent-context-lab.md: agent-context-lab; the note warns not to cite the text loss as proof of behavioural drift
- sources/repos/Qin-sor__agent-context-lab.md: README honest-boundary note; observing the effect needs longer tasks

## History
- 2026-11-16 b32: created from agent-context-lab
- 2026-11-17 b102: Sources line from the agent-context-lab repo note (sources/repos path)
