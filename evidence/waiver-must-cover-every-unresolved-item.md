---
name: A waived gate needs an exception for every unresolved item
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Accept a waived gate only when a current waiver or concession record covers every unresolved item; missing evidence with no exception record is blocked, and gate integrity, subject binding and identity controls cannot be waived.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: contracts/semantics.py and docs/agile-v-runtime/09_EXCEPTION_AND_WAIVER_CONTRACT.md; the function docstring still lists residual-risk acceptance while the code set does not

## History
- 2026-11-17 b87: created from the Agile V skills repo note
