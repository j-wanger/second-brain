---
name: Bisect a failed combined gate, and require each blamed member to pass alone
kind: technique
attached_to:
  - {to: small-shards-localize-failures, as: technique}
---
When gates fail on merged changes, re-assemble subsets on the same base and bisect to a minimal failing set. Block it as a conflict only if each member passes alone; if the full set passes on re-assembly, call it flaky.

## Sources
- notes/items/gh-yongjip-mergetrain.md: mergetrain _bisect_failed_train; survivors re-run as a fresh train, so nothing ships without a full pass

## History
- 2026-11-17 b71: created from mergetrain
