---
name: An architect agent turns failing tests into a few prioritized requirements
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
An architect agent reads failing-test summaries and tracebacks and writes 1 to 5 requirements (location, description, contract, acceptance), ordered by most tests unblocked, errors before failures, shared modules first; a programmer agent implements them.

## Sources
- notes/items/arxiv-org-abs-2603-03823.md: SWE-CI prompt.jinja2; untested against raw test output

## History
- 2026-11-16 b50: created from SWE-CI
