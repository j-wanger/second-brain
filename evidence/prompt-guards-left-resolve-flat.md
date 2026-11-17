---
name: Read-first and test-first prompt guards left resolve rate flat
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Prompting one model to state its reading first or to write a failing test first changed nothing; the test-first guard moved its resolve rate from 44.4% to 44.0% while mean steps rose from 10.5 to 17.2.

## Sources
- notes/items/arxiv-org-abs-2603-25764.md: Section 5.6, Appendix B; one model, prompt text not published

## History
- 2026-11-16 b65: created from the silent semantic failures preprint
