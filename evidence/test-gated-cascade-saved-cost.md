---
name: A test-gated small-to-large cascade cut cost at equal accuracy against random plans
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Escalating from small to large code models when self-generated tests failed saved 26% of cost on average and 70% at best at the same accuracy, against random single-model self-testing plans; one family ranged 11, 11 and -2%.

## Sources
- notes/items/arxiv-org-abs-2405-15842.md: Table 2; against the best single-model plan the gain is smaller, sometimes zero; short functions, pass@1, prompt tokens excluded

## History
- 2026-11-17 b72: created from the code-model cascade paper
