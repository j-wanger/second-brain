---
name: Code filters and a judge cut 31,677 model mutants to 4,660
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Of 31,677 model-written mutants over 10,795 classes, 9,095 built and passed the existing tests; 2,246 of those were identical to the original; a model judge called 1,016 equivalent, 1,173 unsure and 4,660 non-equivalent.

## Sources
- notes/items/arxiv-org-abs-2501-12862.md: ACH Table 2
- notes/items/engineering-fb-com-2025-09-30-security-llms-are-the-key-to-mutation-testing-and-.md: the post repeats the funnel to 571 tests and adds that about 25% of mutants were textually identical to the original, dropped by plain lexical comparison; engineers accepted 73% of the 571 tests

## History
- 2026-11-16 b25: created from ACH
- 2026-11-16 b56: Sources line from Meta's mutation-testing post; statement unchanged
- 2026-11-16 f-b56: ACH's 73% engineer acceptance added to the Meta post Sources line, moved from generated-test-funnel (verifier b56, log 8651); statement unchanged
