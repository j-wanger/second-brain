---
name: An automated spec completeness check caught mislabels experts missed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Mutating expected outputs to test spec completeness caught 3 specs that expert reviewers had labelled strong but were not, such as an implication that should have been a bi-implication, letting the empty list pass.

## Sources
- notes/items/arxiv-org-abs-2603-17150.md: Lahiri, Intent Formalization, section 3.2 example

## History
- 2026-11-17 b79: created from the Intent Formalization paper
