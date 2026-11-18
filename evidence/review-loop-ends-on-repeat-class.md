---
name: Review rounds run until clean, and stop for a person when a class repeats
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Rounds continue while each brings new in-scope findings and end when one approves or reports only minor ones. A blocking finding repeating a class already tried, needing a non-local fix, or outside scope stops for a person.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: src/oah/review/rounds.py and docs/concepts.md (unmeasured)
- sources/repos/prime-radiant-inc__shepherd-pr.md: checkpoint every five rounds; stop when a finding class survives its fix, only out-of-scope findings remain, or the reviewer finds new low-severity nits; held in skill text (unmeasured)

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
- 2026-11-18 b149: Sources line from the shepherd-pr repo study
