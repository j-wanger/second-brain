---
name: Label a failure flaky when the test ran no changed code
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Diff the commit against the last build, probe only changed statements, and label a failing test that executed none of them flaky; only warn when non-code files changed. Use the label as a report, not a gate.

## Sources
- notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md: DeFlaker differential coverage; coverage misses data files, config and reflection, so a real regression can read as flaky

## History
- 2026-11-16 b12: created from DeFlaker
