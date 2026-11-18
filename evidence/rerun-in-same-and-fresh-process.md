---
name: Rerun a failed test in the same and in a fresh process
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Confirm a flaky failure by rerunning the failed test both in the same JVM and in a fresh JVM; a test that failed then passed in either is flaky, and the report names which environment recovered.

## Sources
- sources/repos/gmu-swe__deflaker.md: DeflakerReportingMojo.java; read, not run

## History
- 2026-11-17 b128: created from the DeFlaker repo study
