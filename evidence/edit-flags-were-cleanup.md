---
name: Test-file edit flags were mostly harmless cleanup
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Every file-edit flag in one run was an agent deleting the test runner after its solution was already correct; one real modification also came with a correct solution. Do not count a deletion as a hack without a rule.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie sec 4.1-4.2

## History
- 2026-11-16 b17: created from EvilGenie
