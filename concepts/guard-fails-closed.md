---
name: A guard that cannot check blocks
aliases: [fail closed, no silent skip]
kind: principle
parent: guard-the-boundary-out-of-reach
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
  - {to: grader-surfaces-uncertainty, type: overlaps, why: "shared: a broken setup must fail loudly, not fall back to a pass; differs: here the failed check is a guard before an irreversible action, so the safe default is to block"}
---
Applied to a guard's own failures: when it cannot read or compute what to check (an unreadable range, empty input, input over a cap), it blocks instead of passing. A guard that fails open lets exactly the unusual case through.

## Implementations
- notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md: ggshield's pre-push scan prints a skip message and returns 0 without a commit range (the case to avoid)
- bound: notes/items/arxiv-org-abs-2607-07405.md: gates aimed at task success, not safety, treat a throwing gate as allow and record it
- notes/items/gh-kensuh-open-agent-harness.md: missing CI is labelled unverified and blocks the land unless a reason is recorded for that exact head (unmeasured)
- notes/items/arxiv-org-abs-2604-28031.md: DriftBench's monitor reads an unparseable reply as no violations and cuts the proposal at 3,000 characters (the case to avoid)
- notes/items/gh-carlrannaberg-claudekit.md: the stop test check prints advice and exits 0 on timeout, so a slow suite never blocks (the case to avoid)
- +29 more like these: notes/items/aclanthology-org-2026-findings-acl-1976.md, notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md (avoid); notes/items/gh-anthropics-sandbox-runtime.md (invalid settings fail); notes/items/gh-anthropics-claude-code-action.md (avoid); notes/items/gh-clirimajeti-codemyrules.md (avoid); notes/items/gh-openqodex-openqodex.md (abstains when incomplete; avoid); notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md; notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md (error exits skip review; avoid); notes/items/arxiv-org-abs-2607-25398.md (missing input passes; avoid); notes/items/arxiv-org-abs-2609-11028.md (grader crash fails); notes/items/gh-dagger-container-use.md (avoid); notes/items/gh-mattpocock-sandcastle.md (no unsandboxed fallback); notes/items/gh-metr-inspect-agents.md; notes/items/gh-openai-symphony.md; notes/items/gh-vitest-dev-vitest.md; notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md (avoid); notes/items/neurips-cc-virtual-2026-172887.md (predicate errors fail); notes/items/gh-gastownhall-gastown.md; notes/items/gh-awslabs-git-secrets.md (avoid); notes/items/arxiv-org-abs-2608-02464.md (unverifiable kept apart); notes/items/arxiv-org-abs-2608-09290.md (comment filter fails open); notes/items/doi-org-10-1145-2950290-2950361.md (no record selects the test); notes/items/boundaryml-com-blog-schema-aligned-parsing.md (mention-count gate; avoid); notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md, notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (uncertain impact runs all); notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md (empty output passes; avoid); notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md (malformed marker runs); notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md (coverage blind spots; always-run); notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md (absent marker skips; avoid); notes/items/doi-org-10-1145-2771783-2771784.md (no record runs)
- +28 more like these: notes/items/aclanthology-org-2026-findings-acl-1976.md, notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md (avoid); notes/items/gh-anthropics-sandbox-runtime.md (invalid settings fail hard); notes/items/gh-anthropics-claude-code-action.md (avoid); notes/items/gh-clirimajeti-codemyrules.md (avoid); notes/items/gh-openqodex-openqodex.md (abstains on incomplete review; avoid); notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md; notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md (error exits skip review; avoid); notes/items/arxiv-org-abs-2607-25398.md (missing input passes; avoid); notes/items/arxiv-org-abs-2609-11028.md (grader crash fails closed); notes/items/gh-dagger-container-use.md (avoid); notes/items/gh-mattpocock-sandcastle.md (no unsandboxed fallback); notes/items/gh-metr-inspect-agents.md; notes/items/gh-openai-symphony.md; notes/items/gh-vitest-dev-vitest.md; notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md (avoid); notes/items/neurips-cc-virtual-2026-172887.md (predicate errors fail, inferred); notes/items/gh-gastownhall-gastown.md; notes/items/gh-awslabs-git-secrets.md (avoid); notes/items/arxiv-org-abs-2608-02464.md (unverifiable kept apart from pass); notes/items/arxiv-org-abs-2608-09290.md (comment filter fails open); notes/items/doi-org-10-1145-2950290-2950361.md (no record selects the test); notes/items/boundaryml-com-blog-schema-aligned-parsing.md (avoid); notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md, notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md; notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md (empty output passes; avoid); notes/items/gh-datadog-dd-trace-js.md (no coverage data: runs); notes/items/gh-giampaolo-psutil.md (unknown identity: signal sent; avoid); notes/items/gh-github-gh-aw.md (warn-mode threat gate; avoid)
- +27 more like these: notes/items/gh-kenryu42-cc-safety-net.md (strict modes); notes/items/gh-kbwo-ccmanager.md (unread judge field auto-approves; avoid, inferred); notes/items/aclanthology-org-2026-findings-acl-1976.md, notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md (avoid); notes/items/gh-anthropics-sandbox-runtime.md (invalid settings fail hard); notes/items/gh-anthropics-claude-code-action.md (avoid); notes/items/gh-clirimajeti-codemyrules.md (avoid); notes/items/gh-openqodex-openqodex.md (abstains on incomplete review; avoid); notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md; notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md (error exits skip review; avoid); notes/items/arxiv-org-abs-2607-25398.md (missing input passes; avoid); notes/items/arxiv-org-abs-2609-11028.md (grader crash fails closed); notes/items/gh-dagger-container-use.md (avoid); notes/items/gh-mattpocock-sandcastle.md (no unsandboxed fallback); notes/items/gh-metr-inspect-agents.md; notes/items/gh-openai-symphony.md; notes/items/gh-vitest-dev-vitest.md; notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md (avoid); notes/items/neurips-cc-virtual-2026-172887.md (predicate errors fail, inferred); notes/items/gh-gastownhall-gastown.md; notes/items/gh-awslabs-git-secrets.md (avoid); notes/items/arxiv-org-abs-2608-02464.md (unverifiable kept apart from pass); notes/items/arxiv-org-abs-2608-09290.md (comment filter fails open); notes/items/doi-org-10-1145-2950290-2950361.md (no record selects the test); notes/items/boundaryml-com-blog-schema-aligned-parsing.md (mention-count gate; avoid); notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md, notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (uncertain impact runs all); notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md (empty output passes; avoid)
- +28 more like these: notes/items/aclanthology-org-2026-findings-acl-1976.md, notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md (avoid); notes/items/gh-anthropics-sandbox-runtime.md (invalid settings fail); notes/items/gh-anthropics-claude-code-action.md (avoid); notes/items/gh-clirimajeti-codemyrules.md (avoid); notes/items/gh-openqodex-openqodex.md (abstains on incomplete review; avoid); notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md; notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md (error exits skip review; avoid); notes/items/arxiv-org-abs-2607-25398.md (missing input passes; avoid); notes/items/arxiv-org-abs-2609-11028.md (grader crash blocks); notes/items/gh-dagger-container-use.md (avoid); notes/items/gh-mattpocock-sandcastle.md (no unsandboxed fallback); notes/items/gh-metr-inspect-agents.md; notes/items/gh-openai-symphony.md; notes/items/gh-vitest-dev-vitest.md; notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md (avoid); notes/items/neurips-cc-virtual-2026-172887.md (predicate errors fail, inferred); notes/items/gh-gastownhall-gastown.md; notes/items/gh-awslabs-git-secrets.md (avoid); notes/items/arxiv-org-abs-2608-02464.md (unverifiable apart from pass); notes/items/arxiv-org-abs-2608-09290.md (comment filter fails open); notes/items/doi-org-10-1145-2950290-2950361.md (no record selects the test); notes/items/boundaryml-com-blog-schema-aligned-parsing.md (mention-count gate; avoid); notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md, notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (uncertain impact runs all); notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md (empty output passes; avoid); notes/items/gh-pramodbasavarajmenasi-siftwise.md (doubt runs all; gate closed); notes/items/gh-qybaihe-mu.md (fallback is host default); notes/items/gh-tach-org-tach.md (spawn edges unseen)

## History
- 2026-11-16 b8: created from the ggshield pre-push reference as a child of guard-the-boundary-out-of-reach (adds: the guard's own failure must block); overlaps grader-surfaces-uncertainty
- 2026-11-16 f-b7: primary hub moved to agent-oversteps-its-limits (promoted f-b7, verifier b7); old primary agent-changes-what-steers-it kept as also
- 2026-11-16 b9: prepush-reads-head-not-pushed-refs (evidence+) attached from lefthook #1612; statement unchanged
- 2026-11-16 b9: refined with open-agent-harness; statement unchanged
- 2026-11-16 f-b9: refined with the git-secrets note (verifier b9 missed item: its silent binary skip is a plain fail-open case); statement unchanged
- 2026-11-16 b11: refined with the static test selection study; reflection-hid-dependencies-from-selection attached; statement unchanged
- 2026-11-16 b12: scanner-misses-from-silent-skips (evidence+) attached; statement unchanged
- 2026-11-16 b12: refined with DriftBench; statement unchanged
- 2026-11-16 b12: refined with DeFlaker; statement unchanged
- 2026-11-16 b13: critic-hook-fails-open (evidence+) attached; statement unchanged
- 2026-11-16 b13: hook-crash-denies-timeout-allows (evidence+) attached; statement unchanged
- 2026-11-16 b14: uncapped-stop-guard-looped (evidence-) attached from Taskmaster: blocking on its own failure with no cap looped; statement unchanged
- 2026-11-16 b14: refined with claudekit; statement unchanged
- 2026-11-16 b14: refined with codemyrules; statement unchanged
- 2026-11-16 b14: refined with OpenQodex (counted line); statement unchanged
- 2026-11-16 b14: DeFlaker line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: reread-before-injecting (technique) attached from Agent Orchestrator; statement unchanged
- 2026-11-16 b15: refined with the SWE-agent review_on_submit_m study (counted line); statement unchanged
- 2026-11-16 b15: tests-pass-gate-runs-suite (technique) attached from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 b18: unparsed-command-fails-closed (technique) attached from BenchShield; statement unchanged
- 2026-11-16 b18: swallowed-exception-voided-check (evidence+) and ran-flag-and-vacuity-guard (technique) attached from When Agent Evaluation Becomes Unreliable; statement unchanged
- 2026-11-16 b18: refuse-over-cap-not-truncate (technique) attached from System1-Arena; statement unchanged
- 2026-11-16 f-b18: counted-line glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 f-b18: refined with HANDBOOK.md (counted line, case to avoid) and BenchShield's I5 (counted line) (verifier b18 missed items: both had been folded into technique Sources lines); statement unchanged
- 2026-11-16 b20: refined with the Claude Code GitHub Action (two instances, counted); ggshield chained-hooks line moved into the counted line to fit the body cap; statement unchanged
- 2026-11-16 b20: refined with sandbox-runtime; statement unchanged
- 2026-11-16 b21: refined with container-use; statement unchanged
- 2026-11-16 b22: validate-copy-out-paths and context-injection-failure-fails-run (technique) attached from Sandcastle; refined with Sandcastle (counted line); statement unchanged
- 2026-11-16 b22: refined with METR inspect-agents (counted line); statement unchanged
- 2026-11-16 b22: Sources line on context-injection-failure-fails-run (widened) and refined (counted line) from Symphony; statement unchanged
- 2026-11-16 b23: incomplete-candidate-blocks-batch (technique) attached from Gear; statement unchanged
- 2026-11-16 b23: score-file-via-exit-trap (technique) attached from SWE-bench Pro; statement unchanged
- 2026-11-16 b24: refined with Vitest (counted line); four '(the case to avoid)' markers shortened to '(avoid)' for room; statement unchanged
- 2026-11-16 b24: refined with Test Impact Analysis (counted line); three glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b24: selector-blind-to-resource-files (evidence+) attached from Test Impact Analysis; statement unchanged
- 2026-11-16 b24: refined with Red-Teaming the Grader (counted line); sandbox-runtime gloss shortened for room; statement unchanged
- 2026-11-16 b25: refined with SWE-Mutation (counted line, the case to avoid; four glosses shortened for room); statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 17 lines counted; glosses shortened, no source dropped
- 2026-11-16 b28: unknown-property-throws (technique) attached; statement unchanged
- 2026-11-16 b29: refined with the SWE-Mutation final PDF note (counted line); statement unchanged
- 2026-11-16 b31: refined with Gas Town (counted line); statement unchanged
- 2026-11-16 b33: bounded with Reason Less, Verify More (gates for task success fail open by design); git-secrets line folded into the count and four tail glosses shortened for room; statement unchanged
- 2026-11-16 b33: refined with the agent failure detection paper (counted line); statement unchanged
- 2026-11-16 b33: refined with OpenCodeReview (counted line; three tail glosses shortened for room); statement unchanged
- 2026-11-16 b34: Implementations line from the schema-aligned parsing study, the case to avoid (counted in the overflow); statement unchanged
- 2026-11-16 b34: Implementations line from the test impact analysis post (counted in the overflow); statement unchanged
- 2026-11-16 b34: Implementations line from the second copy of the test impact analysis post (counted in the overflow); statement unchanged
- 2026-11-16 b34: Implementations line from the CodeScene refactoring case, the case to avoid (counted in the overflow); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with the Datadog Test Impact Analysis docs (three counted lines); two glosses shortened for room; statement unchanged
- 2026-11-16 b35: empty-list-nearly-deleted-all (evidence+) attached from GitLab's changelog docs; statement unchanged
- 2026-11-16 b35: refined with the Ekstazi paper (counted line); two glosses shortened for room; statement unchanged
- 2026-11-16 b36: tool-failure-streak-escalation (technique) attached from the ocr repo; statement unchanged
- 2026-11-16 b36: gate-passes-only-on-literal-true and aggregate-job-counts-skips-as-failures (technique) attached from prepush-ci; statement unchanged
- 2026-11-16 b36: refined with dd-trace-js (counted line); skip-nothing-when-skip-list-fails (technique) attached; statement unchanged
- 2026-11-16 b36: guard-dead-after-strict-reparse (evidence+), lenient-in-strict-out-hook and strongest-verdict-wins (technique) and replay-real-payloads-through-guard (technique) attached from Cupcake; statement unchanged
- 2026-11-16 b36: refined with psutil (counted line); forge-identity-to-test-guard (technique) attached; statement unchanged
- 2026-11-16 b36: refined with gh-aw (counted line; two older glosses shortened for room, wording only); statement unchanged
- 2026-11-16 b36: scan-error-reads-no-leaks (evidence+) attached from gitleaks #2218; statement unchanged
- 2026-11-16 b37: refined with ccmanager (counted line, the case to avoid); statement unchanged
- 2026-11-16 b37: refined with CC Safety Net (counted line); guard-stage-error-or-budget-denies (technique) attached; statement unchanged
- 2026-11-16 b38: refined with siftwise (counted line); statement unchanged
- 2026-11-16 b38: unexecutable-hooks-went-unseen (evidence+) attached from Andon; statement unchanged
- 2026-11-16 b38: path-compare-changed-collected-tests (evidence+) attached from pytest issue 11895; statement unchanged
- 2026-11-16 b38: ci-router-bugs-all-under-tested (evidence+) and run-by-default-skip-needs-reason (technique) attached from CPython's CI change router; statement unchanged
- 2026-11-16 b38: refined with mu (counted line); statement unchanged
- 2026-11-16 b38: exit-code-precedence-over-parsed-results (technique) attached from Captain; statement unchanged
- 2026-11-16 b38: detector-throw-silently-dropped (evidence+) attached from aislop; statement unchanged
- 2026-11-16 b38: refined with tach (counted line); statement unchanged
- 2026-11-16 b38: coverage-selection-with-safety-rules (technique) and coverage-selection-misses-import-time-code (evidence+) attached from pytest-testmon; statement unchanged
