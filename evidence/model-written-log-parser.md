---
name: Have a model write each test runner's log parser once
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Give a model raw output from a repository's test run and have it write a standard-library-only parser that maps the log to a per-test status, passed, failed or skipped, which then grades every run.

## Sources
- sources/repos/SWE-rebench__SWE-rebench-V2.md: prompts/installer/log_parser.j2; how often the parsers misread logs is not measured in the repo

## History
- 2026-11-17 b104: created from the SWE-rebench V2 repo study
