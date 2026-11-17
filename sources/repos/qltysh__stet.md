---
repo: qltysh__stet
url: https://github.com/qltysh/stet
commit: 35e9b2ffb7ba1cd8ed12def38cb3b121e851628a
studied: 2026-11-16
files_read: [README.md, crates/stet-core/src/selection.rs, scripts/benchmark-fixture.sh, docs/plans/2026-04-12-001-feat-stet-init-command-plan.md]
---
Rust CLI for selective test execution: it records which files each test opens via an LD_PRELOAD/DYLD interceptor, then reruns only tests whose traced dependencies changed, for Minitest, Pytest and Bun.

## Nothing general

A general CI test-selection tool with no agent, context or evaluation angle in its code or docs and no reported measurements; its ideas are generic software engineering.
