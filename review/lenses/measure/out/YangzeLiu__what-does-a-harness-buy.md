---
repo: YangzeLiu__what-does-a-harness-buy
lens: measure
docs_read: [benchmarks/selection_protocol.md]
---
## Items

### finding: After excluding one repo (8 tasks) from a frozen SWE-bench Verified sample, a clean redraw churned 72 of 150 instances, while incremental drop-and-fill churned 4 in main150 and 3 in pilot30.
file: `benchmarks/selection_protocol.md`
> (3) the order in which the RNG is consumed. A clean redraw (`--mode fresh`)
> churned 72 of 150 instances, which would mean pulling 72 new container images
> and discarding pilot rollouts already run, to fix an 8-instance problem. The
file: `benchmarks/selection_protocol.md`
> Actual churn: 4 instances in main150 and 3 in pilot30.
file: `benchmarks/selection_protocol.md`
> Known side effects, both within the sanity thresholds:
>
> 1. pilot30 repo coverage falls from 10 to 8 (psf/requests and pylint are
>    lost), still above the floor of 6.
limits: one exclusion event (psf/requests, verifier hung to a 3000 s timeout on network access); seed 20260901; the incremental lists keep exact quotas, but the pilot's problem-statement long tail thinned from 16.7% to 13.3%.
