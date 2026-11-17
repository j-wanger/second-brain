---
repo: oven-sh__bun
url: https://github.com/oven-sh/bun
commit: 98cda0d8b1243fc3dbf6963f0a12e708efb20d80
studied: 2026-11-16
files_read: [CONTRIBUTING.md, test/README.md, test/flaky-tests.txt, test/expectations.txt, scripts/runner.node.ts, .buildkite/ci.ts]
---
This clone is a sparse checkout of Bun's CI and test-runner tooling (Buildkite pipeline, test runner with retries and a flaky-test list, test expectations), not the runtime itself.

## Nothing general

The checked-out files are CI infrastructure for a JavaScript runtime (where "agents" means Buildkite build machines); flaky-test retries and annotations are generic software engineering with no agent or context-engineering angle.
