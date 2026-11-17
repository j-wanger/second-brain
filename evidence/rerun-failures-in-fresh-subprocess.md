---
name: Re-run failed tests in fresh subprocesses, one worker
kind: technique
attached_to:
  - {to: isolate-the-retry, as: technique}
---
Re-run failed tests once, each in a fresh subprocess with one worker and no fail-fast. Re-running in the main process lost the final report whenever a test crashed or hung; one worker limits load effects between tests.

## Sources
- notes/items/gh-python-cpython-pull-108896.md: CPython regrtest, issue gh-108834 and main.py _rerun_failed_tests; design rationale, unmeasured

## History
- 2026-11-16 b47: created from the CPython --fail-rerun pull request
- 2026-11-16 f-b47: moved from retry-only-on-the-cause to the new idea isolate-the-retry (verifier b47)
