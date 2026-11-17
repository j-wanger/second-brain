---
name: Turns that fixed static-analysis findings also introduced new ones
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
In a model repair loop driven by linter and scanner findings, about 5% of turns added security findings, and convention findings often came back.

## Sources
- notes/items/arxiv-org-abs-2508-14419.md: section IV

## History
- 2026-11-16 b50: created from the static-analysis feedback loop paper
