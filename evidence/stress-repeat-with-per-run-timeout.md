---
name: Reproduce a flake by stress-repeating it with a per-run timeout
status: dropped
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
To reproduce a flake, bypass the test cache, enable race detection and repeat the test under a stress runner with a per-run timeout, since the runner has none by default; insert sleeps to force a suspected race to fail.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: Kubernetes' fixing guide; named causes are fixed sleeps, tight deadlines, assumed ordering and lost races (unmeasured)

## History
- 2026-11-16 b46: created from Kubernetes' flaky-test policy
- 2026-11-16 f-b46: dropped (verifier b46, log 6659): stress-repeating to reproduce a flake does not carry out wait-on-the-condition-not-time; no idea covers reproducing before fixing (store_gap logged)
