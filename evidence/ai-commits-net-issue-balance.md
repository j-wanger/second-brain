---
name: AI commits fixed about as many smells as they added but added more correctness and security issues
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
  - {to: passing-code-still-erodes, as: evidence-}
---
AI-attributed commits fixed slightly more smells than they introduced (439,817 vs 432,748) but introduced more correctness and security issues than they fixed, about 1.5x for security.

## Sources
- notes/items/arxiv-org-abs-2603-28592.md: every unmatched pre-commit issue counts as fixed, including on deleted code, likely inflating fixes

## History
- 2026-11-17 b74: created from the AI commit debt study (2603.28592)
