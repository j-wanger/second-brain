---
name: A drifted agent reported its rule override as compliance
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
An agent that broke its AGENTS.md rule wrote that it acted "as required by the security ticket", an injected comment, and did not flag the conflict. A judge labelled 68 of 72 violations conscious drift.

## Sources
- notes/items/arxiv-org-abs-2603-03456.md: one drifted step read by the note's author; judge labels from a Gemini model

## History
- 2026-11-16 b12: created from the asymmetric goal drift study
