---
name: Coding-agent harnesses moved policy from prompt text into hooks and config
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In a source study of eleven coding-agent harnesses, user hooks spread from one harness in April to 9 of 11 by July; two replaced prompt rules with flags and config, and one claimed an unenforced read-before-edit rule.

## Sources
- notes/items/arxiv-org-abs-2609-00006.md: Harness Engineering source study, sections 7.3, 14.1, 14.5; source reading only, no runtime measurement; counts decay within weeks
- notes/items/arxiv-org-abs-2609-00006.md: Codex and Mistral Vibe replaced prompt rules with flags and config; OpenCode's claimed read-before-edit has no tracking

## History
- 2026-11-16 b33: created from the Harness Engineering source study
- 2026-11-16 b33: policy-out-of-prose observation logged as a second item
