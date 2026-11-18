---
name: Run coding agents in an egress-locked pod that cannot push
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Run each coding-agent cell in an egress-locked pod with code-host DNS blackholed, git remotes scrubbed, PATH shims that deny push, and history after the base commit pruned.

## Sources
- notes/items/arxiv-org-abs-2607-27250.md: section 3.2, pod/
- sources/repos/codeprakhar25__context-files-coding-agents.md: deny patterns added after an agent opened a real PR, a pre-tool hook denying git push, commit, remote and gh, and an egress check asserting the code host is unreachable

## History
- 2026-11-16 b30: created from the two-agent context-file ablation
- 2026-11-17 b119: Sources line from the context-files-coding-agents repo study; statement unchanged
