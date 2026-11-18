---
name: Rerun CI only on failures classified flaky, any deterministic part blocking
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
An agent labels a failed CI run flaky or deterministic; any deterministic or uncertain failure makes it deterministic. Only flaky runs rerun, up to 3 times with exponential backoff, after rechecking the run and the change's head are unchanged.

## Sources
- sources/repos/astral-sh__uv.md: diagnose-workflow-failure prompt and workflow; unmeasured

## History
- 2026-11-17 b115: created from the uv repo study
