---
name: Most generated tests fell to code filters; engineers took most survivors
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
75% of test classes got a generated test that builds, 57% one that also passes reliably, 25% one that also raises coverage; per-trial yield was 4-5%. Engineers accepted 73% of the survivors.

## Sources
- notes/items/arxiv-org-abs-2402-09171.md: TestGen-LLM Tables 3-6 and sections 3.4, 4; 73% is acceptance after four filters, not a measure of test quality; 11.5% of classes were improved
- notes/items/engineering-fb-com-2025-09-30-security-llms-are-the-key-to-mutation-testing-and-.md: ACH's generated tests were also accepted by engineers 73% of the time; 36% were judged privacy-relevant

## History
- 2026-11-16 b25: created from TestGen-LLM
- 2026-11-16 b56: Sources line from Meta's mutation-testing post; statement unchanged
