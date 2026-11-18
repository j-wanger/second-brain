---
name: Review rounds run until clean, and stop for a person when a class repeats
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Rounds continue while each brings new in-scope findings and end when one approves or reports only minor ones. A blocking finding repeating a class already tried, needing a non-local fix, or outside scope stops for a person.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: src/oah/review/rounds.py and docs/concepts.md (unmeasured)

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
- 2026-11-18 b149: Sources line from the shepherd-pr repo study
- 2026-11-18 f-b149: verifier b149 (log 19967): the same repository's round checkpoint and stop rules are already held as the case to avoid on limits-outside-the-agent (f-b38), so storing them again as support duplicated the design; prime-radiant-inc__shepherd-pr line removed; statement unchanged
