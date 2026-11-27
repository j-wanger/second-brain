---
name: "Zero observed events do not prove no risk"
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea zero-count-bounds-the-rate, its lines kept verbatim"
---
No observed events does not prove no risk. Where the claim needs a bound, choose a method suited to the sample size, dependence and stopping procedure, state its assumptions and distinguish untested cases.

## Sources

- notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md: an eval rule: when a dimension has no holdout, results say "untested", not "zero failures" (unmeasured)
- notes/items/doi-org-10-1001-jama-1983-03330370053031.md: the rule of three solves (1-p)^n = 0.05, so p is about 3/n; 4.6/n for 99% and 6.9/n for 99.9%
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: three clean runs barely prove a flake fix; a 10% flake passes three in a row 73% of the time (inferred)
- notes/items/arxiv-org-abs-2610-14460.md: size the sample on the stratum actually exposed to a change before collecting: a 3% bound needs zero failures in about 99 independent units (unmeasured)
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: a timing-related failure may not recur on one replay; write a miss as 'not reproduced in n runs', not 'not a bug' (the note's proposal)
- bound: notes/items/doi-org-10-1001-jama-1983-03330370053031.md: the bound holds only for independent trials sharing one rate, an event defined before counting, and a stop at a pre-set n (the last two the note's inference)
- notes/items/uber-com-blog-flaky-tests-overhaul.md: at low run volume a pass streak proves little (a 1-in-20 flake passes 20 runs 36% of the time), so open and close flake records on events (the note's inference)
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: treat 'fix merged' or 'issue closed' as unproven; close a flake record only with clean runs sized to its failure rate, or by counting main runs since the fix (the note's proposal)
- sources/repos/golang__build.md: watchflakes counts builds on the affected builders since the last flake, not elapsed time, needing 20 before silence counts, and counts flakes sharing one commit once so the rate is not overstated (unmeasured)
## History
- 2026-11-18 c: demoted from idea zero-count-bounds-the-rate: 'Applied to a zero count... the 95% upper bound on the rate is about 3/n. Report that bound' is a specific way to 'compute intervals and report the spread with each score' at the edge case of zero events.
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-idea-rewordings-2026-11-27.md); READ record (2026-11-16T21:07:06.020Z) unchanged; Atlas recording at the evaluation theme closeout.
