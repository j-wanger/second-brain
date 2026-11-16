---
name: A weak independent tester makes repair worse
aliases: [tester quality gates feedback]
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence-}
  - {to: independent-verifier, as: evidence+}
---
A repair agent alone resolved 61.2%; with a weak tester's tests 57.3%, a strong tester's 65.3%, the oracle test 69.4%. An outside check helps only above some quality, so measure the checker before feeding its verdicts back.

## Sources
- notes/items/arxiv-org-abs-2609-09133.md: ExecCritic Table 2; the repairer was told the test may be wrong and could keep its original patch; interaction not statistically significant (3 repair runs)

## History
- 2026-11-16 b4: created from ExecCritic
