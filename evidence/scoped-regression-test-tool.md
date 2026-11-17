---
name: Give the agent one issue-scoped regression-test tool and forbid other test runs
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Give a coding agent a tool that runs only the regression tests selected for the issue with the project's correct test command, make a baseline run mandatory before any edit, and forbid running tests by other means.

## Sources
- sources/repos/IBM__Issue-Test-Localizer.md: tools/regression_tests/config.yaml and tools/swe_agent_config.yaml (unmeasured here; the measured effect is in mandatory-regression-runs-raised-resolution)

## History
- 2026-11-17 b95: created from the Issue-Test-Localizer repo study
