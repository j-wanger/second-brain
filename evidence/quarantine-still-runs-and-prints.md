---
name: Quarantined tests still run and are counted in the output
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Run quarantined tests and print them with counts ("2 of 5 failures under quarantine"). Only explicit commands write the checked-in flaky and quarantine lists; a detected fail-then-pass is reported, not added.

## Sources
- notes/items/gh-rwx-research-captain.md: run.go and the local flakes.yaml and quarantines.yaml; a suite-wide quarantine flag still forces exit 0
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: a known-flaky test still runs and reports but stops blocking; neither cited source says how a test enters or leaves quarantine
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: flaky or costly suites stay in non-blocking informing jobs that still run, out of the merge-blocking set
- notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md: Trunk keeps quarantined tests running and reporting but not blocking; no thresholds given

## History
- 2026-11-16 b38: created from Captain
- 2026-11-16 b40: Sources line from Tian Pan's merge-queue post
- 2026-11-16 b46: Sources line from Kubernetes' flaky-test policy
- 2026-11-16 b48: Sources line added from Tian Pan's flaky-tests post
- 2026-11-16 f-b46: Kubernetes Sources line removed (verifier b46, log 6661): informing jobs support neither printing quarantined failures with counts nor command-only list writes; the fact is already in quarantine-needs-owned-issue
