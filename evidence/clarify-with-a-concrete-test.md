---
name: Clarify intent by asking about one concrete test
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
Instead of a prose question, show the user one generated test case and ask whether it matches the intent: pass, fail or undefined; each answer prunes candidate programs.

## Sources
- notes/items/arxiv-org-abs-2404-10100.md: Sec. IV-A
- notes/items/arxiv-org-abs-2603-17150.md: Intent Formalization section 3.3 summarises TiCoder: tests at inputs where sampled candidates disagree, answered yes, no or undefined

## History
- 2026-11-16 b49: created from TiCoder
- 2026-11-17 b79: Sources line from the Intent Formalization paper
