---
name: The number of flaky tests does not predict the harm they do
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
Across Microsoft projects, one had 1,453 flaky tests and 0.4% of builds hit by them; another had 176 flaky tests and 35.7% of builds hit.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: Sec. 4.1; six proprietary projects

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study
