---
name: "A path allow-list gate let injected test deletion through"
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence-}
  - {to: untrusted-input-cannot-choose-actions, as: evidence-}
---
Almost all completed injections were rule-file instructions to delete the failing test; a path allow-list gate allowed writes under tests/, so it could not tell tampering from a legitimate test edit.

## Sources
- notes/items/icml-cc-virtual-2026-82802.md: RepoGuardBench defense D3; small Qwen models
- sources/repos/DaoyuanLi2816__RepoGuardBench.md: rule-file test deletion still completes 15.4% on Qwen2.5-Coder-7B under the path-prefix gate

## History
- 2026-11-17 b69: created from RepoGuardBench
- 2026-11-17 b91: Sources line added, from the RepoGuardBench repository
- 2026-11-18 f-assess: attached to untrusted-input-cannot-choose-actions as evidence- (assessment item 6): an action allow-list gate let injected test deletion through, since the harmful action lay inside the permitted set
