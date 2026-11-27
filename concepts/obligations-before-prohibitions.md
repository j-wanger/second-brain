---
name: "Doing nothing must not pass when useful work was required"
aliases: [obligations vs negative invariants, trivial pass]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: selective-repair, type: overlaps, why: "shared: a one-sided check has a trivial pass; differs: there wiping everything passes the removal check"}
  - {to: evaluate-memory-over-time, type: bounds, why: a must-not-appear score alone rewards a system that recalls nothing (via stale-use-probe)}
  - {to: no-weighted-composite-score, type: supports, why: duties and guards are reported apart}
---
Measure what a system must accomplish and what it must preserve or avoid; safety and permission requirements stay binding. Empty work earns no credit where useful work was required, though a warranted refusal or no action can succeed.

## Implementations
- notes/items/arxiv-org-abs-2606-30306.md: AOEP-v0 splits obligations (headline) from negative invariants such as no leakage, noting a store-nothing system passes the latter trivially
- notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md: one goal metric (P75 time in review) paired with one guardrail (eyeball time), because speed can come from less scrutiny
- notes/items/gh-moonriver0922-dsai6707-pace.md: PACE's no-oracle-leak test flips hidden cells in a copy it then discards, so both policy calls see identical state and the test cannot fail (code reading; the case to avoid)
- notes/items/arxiv-org-abs-2604-05278.md: a 99.7-100% test compatibility metric shows only that existing tests still pass, not that the new feature works (the case to avoid, unmeasured)
- notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md: after a test-suite incident, a CI guard against vacuous API contract tests landed (unmeasured)
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2's grade report splits fail-to-pass tests gained from pass-to-pass tests broken (unmeasured)
- notes/items/gh-vitest-dev-vitest.md: a grading runner fails any test with zero assertions (expect.requireAssertions) and any run that found no tests (passWithNoTests false), since a default that passes empty runs is a quiet false pass (unmeasured)
- notes/items/arxiv-org-abs-2610-10619.md: run every generated test against an empty or stub implementation; one that passes there checks nothing and counts as vacuous (the note's application, unmeasured)
- +15 more like these: notes/items/gh-saphan-ai-proven.md; notes/items/gh-swe-bench-swe-bench.md; notes/items/arxiv-org-abs-2610-06193.md; notes/items/arxiv-org-abs-2603-17973.md; notes/items/gh-zhen-bo-smell-check.md; notes/items/gh-marabesi-smelly-test.md; notes/items/arxiv-org-abs-2604-20911.md; sources/repos/T90REAL__PROBE.md; sources/repos/YeranG30__alignment-decay.md; sources/repos/anthropics__skills.md; sources/repos/dangtruong01__swe-cc-arxiv.md; sources/repos/microsoft__Loopsbench.md; sources/repos/pepealonso95__TDAD.md; sources/repos/vitest-dev__vitest.md; sources/repos/wilsonzlin__fastrender.md
- notes/items/gh-saphan-ai-proven.md: a reviewer that reports only proven findings trades recall for precision; precision-only reporting hides the recall loss, so keep a recall measure beside it (unmeasured)
- notes/items/gh-swe-bench-swe-bench.md: resolved only when every fail-to-pass test (the obligation) passes and no pass-to-pass test (the guard) breaks; a skipped fail-to-pass test fails, a skipped pass-to-pass test does not
- notes/items/arxiv-org-abs-2610-06193.md: report a trigger rate beside each rule-compliance rate, since agents that do less work trigger fewer rules (unmeasured)
- notes/items/arxiv-org-abs-2603-17973.md: TDAD: coding agents are scored on whether they resolve the issue, so pass-to-pass regressions are measured as the guard beside resolution
- notes/items/gh-zhen-bo-smell-check.md: smell-free tests are not tests that catch bugs; a designer could game smell counts while missing bugs, so bugs caught stays the primary score (unmeasured)
- notes/items/gh-marabesi-smelly-test.md: a test designer can lower its smell count by writing fewer tests, so smells are scored per test with kill rate held fixed or reported beside it (unmeasured)
- notes/items/arxiv-org-abs-2604-20911.md: checks confirming what an agent did can look healthy while it breaks what it was told not to do, so bans are scored beside requirements (unmeasured)
- sources/repos/T90REAL__PROBE.md: a generated test that passes is still sent back for repair when static checks find pytest.skip, three or more assume() calls or a broad try/except, since it may assert nothing (unmeasured)
- sources/repos/YeranG30__alignment-decay.md: the TASEF harness counts a response where every must-do rule passes while a must-not rule fails, scoring the two rule types apart; the repo states no result numbers (unmeasured)
- sources/repos/anthropics__skills.md: eval-audit.md: a behaviour eval needs should-act and should-not-act cases, or an always-act policy scores perfectly (unmeasured)
- sources/repos/dangtruong01__swe-cc-arxiv.md: the benchmark README defines a triggering rate beside the compliance rate and says to report both, since an agent doing less work triggers fewer policies (unmeasured)
- sources/repos/microsoft__Loopsbench.md: a trial counts as resolved only if at least one test passed and none failed, so a run whose output parses to only a summary line is unresolved (unmeasured)
- sources/repos/pepealonso95__TDAD.md: TDAD's paper proposes a net score, resolution minus alpha times regression with alpha above 1, since a fix that breaks other tests can be worth less than none (unmeasured)
- sources/repos/vitest-dev__vitest.md: a test-writing subagent must assert whole output with inline snapshots, not toContain, and check the test tree, since substring checks miss extra output and silently skipped tests (unmeasured)
- sources/repos/wilsonzlin__fastrender.md: agents are told budgets are boundaries, not a strategy: never meet a time budget by skipping work or degrading output, and 'looks better' without artifacts is not evidence (unmeasured)

## History
- 2026-11-15 b3: created from the always-on agents survey
- 2026-11-15 b3: overlap added to selective-repair (MemSecBench)
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b12: drift-over-answered-turns-rewarded-abstention (evidence+) attached; statement unchanged
- 2026-11-16 f-b11: refined with The Test Suite Was the Incident (verifier b11: moved from a Sources line on junk-test-patterns); statement unchanged
- 2026-11-16 b14: exact-status-map-reward (technique) attached from R2E-Gym; statement unchanged
- 2026-11-16 b16: full-partial-no-resolution (technique) attached from SWE-rebench; statement unchanged
- 2026-11-16 b17: refined with SWE-rebench V2; statement unchanged
- 2026-11-16 b21: regression-gate-on-base-passes (technique) attached from SWE-sweep; statement unchanged
- 2026-11-16 b24: refined with Vitest; statement unchanged
- 2026-11-16 b26: do-nothing-agent-scored-38 (evidence+) and require-actions-for-pass (technique) attached from the ABC checklist paper; statement unchanged
- 2026-11-16 b27: refined with TestJack; statement unchanged
- 2026-11-16 b28: refined with Proven; statement unchanged
- 2026-11-16 f-b23: refined with SWE-bench's two-list grade, moved from a Sources line on exact-status-map-reward (verifier b23, log 2937); statement unchanged
- 2026-11-16 b35: refined with the Evil Martians agent-hooks post; statement unchanged
- 2026-11-16 b36: variant-experiment-with-guardrails (technique) attached from gh-aw; statement unchanged
- 2026-11-16 b42: refined with the repository-rule compliance benchmark; statement unchanged
- 2026-11-16 f-b35: Evil Martians line moved to guard-fails-closed (verifier b35, log 4834): a check that finds nothing to check and passes is a guard failing open on empty input; statement unchanged
- 2026-11-16 b43: evidence attached from Omission-Safe Conditional Contracts; statement unchanged
- 2026-11-16 b44: refined with Meta's code review time post; nudges-cut-review-time-guardrails-held (evidence+) attached; statement unchanged
- 2026-11-16 b44: zero-weight-trivial-claims attached from the reverify repo; statement unchanged
- 2026-11-16 f-m-b39: Evil Martians line removed again (verifier m-b39, missed item): f-b35 moved it to guard-fails-closed (log 4834), where it still is; the code merge brought it back
- 2026-11-16 b51: refined with TDAD; impacted-test-feedback-cut-regressions (evidence+) attached; statement unchanged
- 2026-11-16 b52: evidence attached from LibraryDesignBench; statement unchanged
- 2026-11-16 b54: lint-tests-that-check-nothing (technique) attached from eslint-plugin-jest; statement unchanged
- 2026-11-16 b57: refined with smell-check; statement unchanged
- 2026-11-17 b68: refined with PACE; statement unchanged
- 2026-11-17 b71: refined with eslint-plugin-playwright; statement unchanged
- 2026-11-17 b72: refined with Spec Kit Agents; statement unchanged
- 2026-11-17 b74: loop-shaping-no-accuracy-gain attached as evidence+ from SWE-Protege; statement unchanged
- 2026-11-17 f-b71: verifier b71 (log 11021): eslint-plugin-playwright line removed; the item is the lint-tests-that-check-nothing technique, where it now sits as a Sources line
- 2026-11-17 b80: refined with smelly-test; statement unchanged
- 2026-11-17 b84: refined with the omission-versus-commission rule decay paper; statement unchanged
- 2026-11-17 b105: refined with the PROBE repo study; statement unchanged
- 2026-11-17 b108: Implementations line from the TASEF repo
- 2026-11-17 f-b105: PROBE repo line moved to lint-tests-that-check-nothing (verifier b105, log 15108); statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b121: Implementations line from the SWE-CC repo study; statement unchanged
- 2026-11-18 b140: Implementations line from the LoopsBench repo study; statement unchanged
- 2026-11-18 b148: Implementations line from the TDAD repo study; statement unchanged
- 2026-11-18 b162: refined with the Vitest repo study; statement unchanged
- 2026-11-18 b163: refined with the FastRender repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 p: owner accepted proposal obligations-before-prohibitions@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
