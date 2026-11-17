---
name: Attribute commits to an AI tool by identity and trailer rules
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Attribute each commit to the coding tool that made it by rules on actor login, author email, author name and Co-authored-by trailers. In a 100-commit check, 99 of 99 verifiable commits were attributed correctly.

## Sources
- notes/items/arxiv-org-abs-2603-28592.md: collection/config/tools.py; misses AI commits without explicit trailers

## History
- 2026-11-17 b74: created from the AI commit debt study (2603.28592)
