---
name: A cut suite's mutant-kill loss stayed flat over later versions
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Reduced at one version and measured on later ones, a cut suite's loss of mutant kills changed by about -3pp to +2pp, worst case 15.76pp. This holds for regenerated mutants, not real failures.

## Sources
- notes/items/doi-org-10-1145-2635868-2635921.md: FSE 2014, 131 versions 30 commits apart; the note warns not to read it as permission
- conflicts with: reduced-suites-miss-real-failures

## History
- 2026-11-16 b35: created from the test-suite reduction trade-offs paper
