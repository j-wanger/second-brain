---
name: Human-written tests in the prompt raised code correctness
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
Putting human-written tests in the prompt raised one model's correctness on private tests: MBPP 69.7% to 82.5%, HumanEval 78.7% to 87.8%, CodeChef 23.0% to 26.1%; a weaker open model gained about twice as much.

## Sources
- notes/items/arxiv-org-abs-2402-13521.md: Table 1 and 3; single runs; stage 2 runs only after a private-test failure

## History
- 2026-11-16 b49: created from TGen
- 2026-11-16 f-b49: moved from independent-verifier to ask-before-acting-when-ambiguous (verifier b49, log 7313): no checker varies; the gain is from showing the coder tests
