---
name: Match each test's logged steps against a grammar per feature
kind: technique
attached_to:
  - {to: behaviour-coverage-against-intent, as: technique}
---
Instrument components so each logs an ID when used, write each intended feature as a regex over those IDs, and match every test's logged step string against the regexes: feature coverage with no model judge.

## Sources
- notes/items/arxiv-org-abs-2408-01894.md: AutoE2E's E2EBench coverage.py; hand grammars are subjective and only two of eight ship

## History
- 2026-11-16 b70: created from AutoE2E
