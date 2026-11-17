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

- bound: notes/items/arxiv-org-abs-2607-07405.md: gates aimed at task success, not safety, treat a throwing gate as allow and record it
- notes/items/gh-kensuh-open-agent-harness.md: missing CI at the exact head counts as unverified and blocks the land unless a reason is recorded for that exact head (unmeasured)
- notes/items/arxiv-org-abs-2604-28031.md: DriftBench's monitor reads an unparseable reply as no violations and cuts the proposal at 3,000 characters (the case to avoid)
- notes/items/gh-carlrannaberg-claudekit.md: the test hook exits 0 on timeout, so a slow suite never blocks (the case to avoid)
- notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md: the pre-push secret scan prints a skip and returns 0 when it cannot get the commit range (the case to avoid)
- notes/items/gh-anthropics-sandbox-runtime.md: invalid settings fail hard
- notes/items/arxiv-org-abs-2609-11028.md: grader crash fails closed
- notes/items/neurips-cc-virtual-2026-172887.md: predicate errors fail, inferred
- +35 more like these: notes/items/aclanthology-org-2026-findings-acl-1976.md, notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md (avoid); notes/items/gh-anthropics-claude-code-action.md (avoid); notes/items/gh-clirimajeti-codemyrules.md (avoid); notes/items/gh-openqodex-openqodex.md (abstains on incomplete review; avoid); notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md; notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md (error exits skip review; avoid); notes/items/arxiv-org-abs-2607-25398.md (missing input passes; avoid); notes/items/gh-dagger-container-use.md (avoid); notes/items/gh-mattpocock-sandcastle.md (no unsandboxed fallback); notes/items/gh-metr-inspect-agents.md; notes/items/gh-openai-symphony.md; notes/items/gh-vitest-dev-vitest.md; notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md (avoid); notes/items/gh-gastownhall-gastown.md; notes/items/gh-awslabs-git-secrets.md (avoid); notes/items/arxiv-org-abs-2608-02464.md (unverifiable kept apart from pass); notes/items/arxiv-org-abs-2608-09290.md (comment filter fails open); notes/items/doi-org-10-1145-2950290-2950361.md (no record selects the test); notes/items/boundaryml-com-blog-schema-aligned-parsing.md (mention-count gate; avoid); notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md, notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (uncertain impact runs all); notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md (empty output passes; avoid); notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md (malformed marker runs); notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md (coverage blind spots; always-run); notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md (absent marker skips; avoid); notes/items/doi-org-10-1145-2771783-2771784.md (no record runs); notes/items/gh-datadog-dd-trace-js.md (no coverage data: runs); notes/items/gh-giampaolo-psutil.md (unknown identity: signal sent; avoid); notes/items/gh-github-gh-aw.md (warn-mode threat gate; avoid); notes/items/gh-kenryu42-cc-safety-net.md (strict modes); notes/items/gh-kbwo-ccmanager.md (unread judge field auto-approves; avoid, inferred); notes/items/gh-pramodbasavarajmenasi-siftwise.md (doubt runs all; gate closed); notes/items/gh-qybaihe-mu.md (fallback is host default); notes/items/gh-tach-org-tach.md (spawn edges unseen); notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md (no matching files exits 0; avoid); notes/items/gh-scanaislop-aislop.md (a throwing detector and a failing hook both read as success; avoid, read in code, unmeasured)
- +6 more from lanes b39-b42 (listed without their own line): notes/items/kodus-io-en-ai-code-review-recall.md (limit: fail-open only where a human reads later); notes/items/arxiv-org-abs-2507-16459.md (pass stub and unguarded tools, avoid); notes/items/arxiv-org-abs-2603-00822.md; notes/items/gh-resharma-contextcov.md; notes/items/seroter-com-2026-07-22-how-to-share-agentic-coding-artifacts-with-your-teammates.md (newest-folder fallback when the session ID is missing; avoid, inferred); notes/items/stripe-dev-blog-selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-m.md
- notes/items/gh-gitleaks-gitleaks-issues-2129.md: a log-and-move-on callback swallowed a whole-source failure; skipping one bad item is fine, but a failed source must reach the exit code
- notes/items/gh-gitleaks-gitleaks-issues-2129.md: in a pre-push check, any ref line that cannot be mapped to a range must block, not skip; a delete line pushes no content and may pass (inferred)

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
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: bounded with the Kodus recall post (counted line); statement unchanged
- 2026-11-16 b39: missing-selection-input-is-error (technique) attached from Mill's selective-testing post; statement unchanged
- 2026-11-16 b41: refined with ToolGuard; statement unchanged
- 2026-11-16 b41: refined with the ContextCov paper; statement unchanged
- 2026-11-16 b41: refined with the ContextCov repo; statement unchanged
- 2026-11-16 b40: escape-list-of-missed-tests (technique) attached from Google's speculative testing paper; statement unchanged
- 2026-11-16 b40: refined with Seroter's agent-artifact sharing post (counted line); statement unchanged
- 2026-11-16 b40: refined with Stripe's selective test execution post (counted line, bare path for room: a test skipped while recording has unknown dependencies, so always run it); statement unchanged
- 2026-11-16 b40: selection-record-honesty-rules (technique) and recorded-deps-blind-spots (evidence+) attached from the Vitest experimental config docs; statement unchanged
- 2026-11-16 f-m-b35: kensuh, DriftBench, claudekit and ggshield entries unfolded back to full lines (verifier m-b35, log 5380: the folds dropped the 3,000-character cut, the recorded-reason exception, 'so a slow suite never blocks' and the pre-push context); count +40 to +36; statement unchanged
- 2026-11-16 f-b35: sandbox-runtime, 2609-11028 and NeurIPS 172887 counted entries written out as full lines with their glosses unchanged (verifier b35, log 4734: the 'inferred' and 'fails closed' hedges are kept), so the counted line sits past the first 8; count +36 to +33; statement unchanged
- 2026-11-16 f-b35: refined with Evil Martians' hooks post (counted line, the case to avoid), moved from obligations-before-prohibitions (verifier b35, log 4834); statement unchanged
- 2026-11-16 f-b38: refined with aislop (counted line, the case to avoid, read in code), replacing the dropped finding detector-throw-silently-dropped (verifier b38, logs 5253, 5258); statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 4 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b45: Implementations line from the gitleaks issue 2129 study (swallowed source)
- 2026-11-16 b45: Implementations line from the gitleaks issue 2129 study (unmapped ref)
