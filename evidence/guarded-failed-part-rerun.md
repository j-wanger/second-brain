---
name: Rerun failed parts only, refusing when the change may be the cause
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Rerun only the failed parts of a change's CI, and refuse when the change's head no longer matches the approved commit or when any failure log names a file the change touched.

## Sources
- notes/items/gh-nodejs-reliability.md: node-core-utils resume_ci.js with failure_file_scanner.js, which maps test/x.js to x; landed 2026-09-24, after which monthly mean green rates rose from 10-21% to 40% in October and 47% in November, but the rate is per attempt, so reruns themselves add green builds, and causation is unverified
- notes/items/arxiv-org-abs-2603-23054.md: proposed guard of about 10 lines: if the landed commit touched the failing file or its subject module, treat the red as real (inferred)
- notes/items/gh-nodejs-node-blob-main-test-parallel-parallel-status.md: the collaborator guide refuses a resume-ci rerun when failure output names files the PR changed

## History
- 2026-11-16 b22: created from Node.js reliability reports
- 2026-11-16 f-b22: Sources line gains the green-rate dates with the per-attempt caveat, moved from guarded-rerun-green-rate-rise (verifier b22, log 2780)
- 2026-11-16 b41: Sources line from the SCOUT flaky-triage paper
- 2026-11-16 b46: Sources line from Node's parallel.status
