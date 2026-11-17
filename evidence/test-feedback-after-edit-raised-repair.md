---
name: Test results after each edit raised a repair agent most; static analysis less
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
  - {to: feedback-names-the-failure, as: evidence+}
---
On 123 real test failures, a repair agent solved 28.5% plain, 34.1% with static analysis after edits, 43.9% with test results, 42.3% with both; iterations rose from 6.8 to 11.8-12.2. Five runs raised test-only to 61.0%.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: Table III, SR@1; no intervals or significance tests, 43.9 against 42.3 is two tasks
- conflicts with: no-test-runs-barely-moved-resolve

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
- 2026-11-16 b51: conflicts-with line to no-test-runs-barely-moved-resolve (To Run or Not to Run); statement unchanged
