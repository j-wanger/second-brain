---
name: A coverage-based test selector could not see resource-file dependencies
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A coverage-based test selector could not tell which tests depend on a non-code resource file, so users listed such files or it reran everything. Savings averaged 60 to 70%, less when a widely used method changed.

## Sources
- notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md: Testar's author, quoted in Hammant's post; one tool's 2007-era self-report

## History
- 2026-11-16 b24: created from Test Impact Analysis
