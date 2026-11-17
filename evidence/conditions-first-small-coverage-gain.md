---
name: Listing reach conditions before writing a test added a few points
kind: finding
attached_to:
  - {to: plan-tests-before-test-code, as: evidence+}
---
Having the model first list the conditions needed to reach a line, then write the test, added about 2-8 line-coverage points for most models and slightly hurt two.

## Sources
- notes/items/arxiv-org-abs-2406-04531.md: TESTEVAL Table 5; code-visible prompts; a failure case had correct conditions but a test that did not satisfy them

## History
- 2026-11-17 b78: created from TESTEVAL
