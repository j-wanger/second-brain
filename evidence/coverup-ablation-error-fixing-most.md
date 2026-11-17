---
name: Error feedback mattered most in a test generator's ablation; coverage hints least
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
Full CoverUp reached 60% line+branch coverage against 34% fully ablated; removing error fixing cost 14 to 37 points, code context 7 to 16, and coverage information at most 2.

## Sources
- notes/items/gh-plasma-umass-coverup.md: paper RQ2 and RQ5 via the repo study; gpt-4o, temperature 0, single runs per configuration, no sign test; coverage only, no mutation scores

## History
- 2026-11-16 b57: created from CoverUp
