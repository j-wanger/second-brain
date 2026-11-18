---
name: A proposer's mock tests passed on a copy it did not submit
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A coding-agent proposer's own mock tests passed while all three submitted programs failed the real loader: the tests exercised an ignored mirror directory, not the submitted package.

## Sources
- sources/repos/proteus-evolve__Proteus.md: harness-roles pilot; the fix told the proposer to check the assembled submission with the real loader in a fresh process; one iteration on a synthetic fixture

## History
- 2026-11-18 b150: created from the Proteus repo study
