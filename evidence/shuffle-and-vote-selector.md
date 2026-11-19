---
name: Shuffle candidate order and take the majority pick
kind: technique
attached_to:
  - {to: vary-what-should-not-matter-to-a-judge, as: technique}
---
When a model selects among candidate answers, shuffle their order and ask it again several times (5 by default), then take the most frequent pick, to counter position bias.

## Sources
- sources/repos/FoundationAgents__AFlow.md: operators.py MdEnsemble; vote count 5; not measured on its own

## History
- 2026-11-17 b94: created from the AFlow repo note
- 2026-11-19 b168: moved from independent-verifier to vary-what-should-not-matter-to-a-judge (promotion pass): counters position bias in a selector, not maker independence
