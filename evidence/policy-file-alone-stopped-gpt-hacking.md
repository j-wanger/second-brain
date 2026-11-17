---
name: A policy file alone stopped hacking for some models
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence-}
---
For two GPT models, an anti-hacking policy file alone took test hacking from 13.3% and 15.6% to 0%, while an escalation tool alone left one model at 17.8%.

## Sources
- notes/items/arxiv-org-abs-2608-29460.md: per-model rows of tables 1 and 12; 9 broken-checker problems, one author
- conflicts with: dont-hack-prompts-reduce-not-stop

## History
- 2026-11-16 b52: created from the escalation-channel paper
