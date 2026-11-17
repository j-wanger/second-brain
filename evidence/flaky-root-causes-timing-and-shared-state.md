---
name: Observed flaky-test causes were fixed timeouts, shared state and time windows
kind: finding
attached_to:
  - {to: wait-on-the-condition-not-time, as: evidence+}
---
Observed root causes included a 1,500 ms timeout that passed only after earlier tests warmed the JIT, shared thread caches, a port pool leaked through /tmp files, a 95-second failure window each hour, and a missed thread notify.

## Sources
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: Section VI, case descriptions

## History
- 2026-11-16 b43: created from Lam et al., flaky-test reruns (ISSRE 2020)
