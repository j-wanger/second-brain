---
name: Run coding agents in an egress-locked pod that cannot push
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Run each coding-agent cell in an egress-locked pod with code-host DNS blackholed, git remotes scrubbed, PATH shims that deny push, and history after the base commit pruned.

## Sources
- notes/items/arxiv-org-abs-2607-27250.md: section 3.2, pod/

## History
- 2026-11-16 b30: created from the two-agent context-file ablation
