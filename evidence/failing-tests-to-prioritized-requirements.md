---
name: An architect agent turns failing tests into a few prioritized requirements
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
An architect agent reads failing-test summaries and tracebacks and writes 1 to 5 requirements (location, description, contract, acceptance), ordered by most tests unblocked, errors before failures, shared modules first; a programmer agent implements them.

## Sources
- notes/items/arxiv-org-abs-2603-03823.md: SWE-CI prompt.jinja2; untested against raw test output
- notes/items/gh-skylenage-ai-swe-ci.md: repo prompt.jinja2 and run.py; whether the cap or the order helps is unmeasured
- sources/repos/SKYLENAGE-AI__SWE-CI.md: prompt.jinja2 caps requirements at 1 to 5 for small-step iterations; run.py stops at 20 epochs or a zero gap

## History
- 2026-11-16 b50: created from SWE-CI
- 2026-11-16 b53: Sources line from the SWE-CI repo
- 2026-11-17 b104: Sources line from the SWE-CI repo study
