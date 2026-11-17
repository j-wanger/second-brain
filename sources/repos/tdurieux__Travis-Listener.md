---
repo: tdurieux__Travis-Listener
url: https://github.com/tdurieux/Travis-Listener
commit: 0e3d2c45b55570688e9454ffa84314ab35a2a4be
studied: 2026-11-16
files_read: [README.md, logparser/clean_log.js]
---
A Docker-composed crawler that collects Travis CI builds, jobs and logs live to study restarted and flaky builds (MSR 2020 paper), with a log parser that minimizes and normalizes CI logs.

## Nothing general
It is CI-mining research infrastructure with no agent angle; its log minimization (dropping progress lines, stripping ids and timestamps for diffing) is generic log processing, and the paper's measured results are not in the repo.
