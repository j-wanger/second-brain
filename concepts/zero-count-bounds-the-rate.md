---
name: Zero events in n trials bounds the rate, it does not erase it
aliases: [rule of three, zero numerator]
kind: principle
parent: small-gaps-need-intervals
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: small-n-needs-exact-intervals, type: overlaps, why: "shared: the usual interval fails at the edge; differs: this gives the bound for a zero count, that one an interval for any count on few items"}
  - {to: note-is-a-bet, type: supports, why: "a retire-on-no-use decision needs a stop count, which the zero-count bound gives"}
status: dropped
demoted_to: zero-count-bounds-the-rate
---
Applied to a zero count: no events in n independent trials does not mean no risk, since the 95% upper bound on the rate is about 3/n. Report that bound beside every zero.

## Implementations
- notes/items/doi-org-10-1001-jama-1983-03330370053031.md: the rule of three solves (1-p)^n = 0.05, so p is about 3/n; 4.6/n for 99% and 6.9/n for 99.9%
- bound: notes/items/doi-org-10-1001-jama-1983-03330370053031.md: the bound holds only for independent trials sharing one rate, an event defined before counting, and a stop at a pre-set n (the last two the note's inference)
- notes/items/arxiv-org-abs-2610-14460.md: size the sample on the stratum actually exposed to a change before collecting: a 3% bound needs zero failures in about 99 independent units (unmeasured)
- notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md: an eval rule: when a dimension has no holdout, results say "untested", not "zero failures" (unmeasured)
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: treat 'fix merged' or 'issue closed' as unproven; close a flake record only with clean runs sized to its failure rate, or by counting main runs since the fix (the note's proposal)
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: a timing-related failure may not recur on one replay; write a miss as 'not reproduced in n runs', not 'not a bug' (the note's proposal)
- notes/items/uber-com-blog-flaky-tests-overhaul.md: at low run volume a pass streak proves little (a 1-in-20 flake passes 20 runs 36% of the time), so open and close flake records on events (the note's inference)
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: three clean runs barely prove a flake fix; a 10% flake passes three in a row 73% of the time (inferred)
- sources/repos/golang__build.md: watchflakes counts builds on the affected builders since the last flake, not elapsed time, needing 20 before silence counts, and counts flakes sharing one commit once so the rate is not overstated (unmeasured)

## History
- 2026-11-16 b12: created from the zero-numerators paper as a child of small-gaps-need-intervals (an interval for the case people read as no risk)
- 2026-11-16 b15: pass-streak-accepts-flake-fix (technique) and wrong-fix-failed-the-streak (evidence+) attached from Kong's flaky-test post; statement unchanged
- 2026-11-16 b16: overlaps relation to small-n-needs-exact-intervals (Bowyer et al.); statement unchanged
- 2026-11-16 b18: judged-harm-rate-always-zero (evidence+) attached from DreamBench-SWE; statement unchanged
- 2026-11-16 b18: refined with Re-executing Coding-Agent Evaluations; statement unchanged
- 2026-11-16 b18: zero-losses-still-unresolved (evidence+) attached from Re-executing Coding-Agent Evaluations; statement unchanged
- 2026-11-16 b34: Implementations line from the on-call kit; statement unchanged
- 2026-11-16 b35: few-reruns-miss-flakes (evidence+) attached from the flaky-test survey; statement unchanged
- 2026-11-16 b43: evidence attached from Dependable Agents Need Hard and Fuzzy Rules; statement unchanged
- 2026-11-16 b43: evidence attached from Lam et al. 2020 (flaky-test reruns); statement unchanged
- 2026-11-16 b48: refined with the Microsoft flaky-test lifecycle study; statement unchanged
- 2026-11-16 b48: refined with the Microsoft flaky-test lifecycle study (replay misses); statement unchanged
- 2026-11-16 b48: refined with Uber's flaky-tests overhaul post; statement unchanged
- 2026-11-16 b65: refined with Camunda's flaky test gate; statement unchanged
- 2026-11-17 b128: refined with the Go build repo study; statement unchanged
- 2026-11-18 c: demoted to technique zero-count-bounds-the-rate on small-gaps-need-intervals: 'Applied to a zero count... the 95% upper bound on the rate is about 3/n. Report that bound' is a specific way to 'compute intervals and report the spread with each score' at the edge case of zero events.
