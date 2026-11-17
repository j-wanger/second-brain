---
name: Reproduce a flake by stress-repeating it with a per-run timeout
kind: technique
attached_to:
  - {to: reproduce-flake-before-fixing, as: technique}
---
To reproduce a flake, bypass the test cache, enable race detection and repeat the test under a stress runner with a per-run timeout, since the runner has none by default; insert sleeps to force a suspected race to fail.

## Sources
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: Kubernetes' fixing guide; named causes are fixed sleeps, tight deadlines, assumed ordering and lost races (unmeasured)
- notes/items/arxiv-org-abs-2511-14002.md: run the test 1000 times with the race detector and stop if it never fails; 28% of tickets never reproduced

## History
- 2026-11-16 b46: created from Kubernetes' flaky-test policy
- 2026-11-16 f-b46: dropped (verifier b46, log 6659): stress-repeating to reproduce a flake does not carry out wait-on-the-condition-not-time; no idea covers reproducing before fixing (store_gap logged)
- 2026-11-16 f-fix-b47: restored and attached to the new idea reproduce-flake-before-fixing (verifier fix-b47, log 7605): the drop's own store_gap made it new, not out of scope
- 2026-11-17 b73: Sources line from the FlakyGuard paper
