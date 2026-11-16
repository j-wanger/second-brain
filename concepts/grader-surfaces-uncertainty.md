---
name: A grader says when it cannot judge
aliases: [UNCLEAR label]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: guard-fails-closed, type: overlaps, why: "shared: a broken setup must fail loudly, not fall back to a pass; differs: that idea is a guard before an irreversible action, whose safe default is to block"}
  - {to: check-the-scoring-instrument, type: overlaps, why: "shared: a broken setup must fail loudly, not fall back; differs: that one covers counting, cost and record-keeping code, not one verdict"}
  - {to: abstain-when-unsupported, type: overlaps, why: "shared: say it is unknown rather than invent an answer; differs: this is the grader, not the agent under test"}
---
When a grader's evidence does not settle a case, it labels it unclear instead of forcing pass or fail. An unknown never cancels an earlier fail, and a broken setup fails loudly instead of silently falling back.

## Implementations
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce checks return pass, fail, not_applicable, unknown or error; unknown never counts as compliance or clears an earlier fail
- notes/items/arxiv-org-abs-2609-09133.md: ExecCritic: timeouts, collection and infrastructure errors are inconclusive, not evidence against the patch, and add no revision budget
- notes/items/arxiv-org-abs-2611-04399.md: Silent Instrument Errors: re-grading matched solo mode by one exact agent name, so a related name fell to a default path and scores dropped 59-82 points with no error (the case to avoid)
- +20 more like these: notes/items/alignment-openai-com-scaling-code-verification.md (empty-verdict fallback); notes/items/arxiv-org-abs-2412-02883.md (import error counted fail-before; avoid); notes/items/arxiv-org-abs-2603-03800.md; notes/items/gh-clirimajeti-agent-rules-bench.md, notes/items/mill-build-org-blog-4-flaky-tests-html.md, notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md (a green rerun marks the red; a linter crash is a note, not a pass; flakes get a policy, not a blocked merge); notes/items/gh-metr-task-standard.md; notes/items/gh-transluceai-docent.md (silent None; avoid); notes/items/gh-langchain-ai-open-swe.md (dead run closed neutral); notes/items/arxiv-org-abs-2606-07682.md (no verdict: failed run, retried); notes/items/arxiv-org-abs-2610-10961.md; notes/items/arxiv-org-abs-2604-04759.md (UNCLEAR outcome); notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md (one-commit flip marks flaky); notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (failed fetch read as unavailable); notes/items/doi-org-10-1145-2771783-2771784.md (never skip a failing test); notes/items/doi-org-10-1145-3476105.md (flake, red twice, setup failure apart); notes/items/gh-alibaba-aacr-bench.md (failures scored as found nothing; avoid); notes/items/gh-prime-radiant-inc-shepherd-pr.md (malformed is never green); notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md (push failure swallowed; avoid, inferred); notes/items/arxiv-org-abs-2404-13076.md (unexpected judge rows dropped uncounted; avoid); notes/items/arxiv-org-abs-2608-08311.md (below quorum no clean pass); notes/items/arxiv-org-abs-2604-20006.md (broad except cut three judges to one; avoid)
- notes/items/nx-dev-docs-concepts-sync-generators.md: a crashed generator reports apart from drift (unmeasured)
- +23 more like these: notes/items/alignment-openai-com-scaling-code-verification.md (empty-verdict fallback); notes/items/arxiv-org-abs-2412-02883.md (import error counted fail-before; avoid); notes/items/arxiv-org-abs-2603-03800.md; notes/items/gh-clirimajeti-agent-rules-bench.md, notes/items/mill-build-org-blog-4-flaky-tests-html.md, notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md (a green rerun marks the red; a linter crash is a note, not a pass; flakes get a policy, not a blocked merge); notes/items/gh-metr-task-standard.md; notes/items/gh-transluceai-docent.md (silent None; avoid); notes/items/gh-langchain-ai-open-swe.md (dead run closed neutral); notes/items/arxiv-org-abs-2606-07682.md (no verdict: failed run, retried); notes/items/arxiv-org-abs-2610-10961.md; notes/items/arxiv-org-abs-2604-04759.md (UNCLEAR outcome); notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md (one-commit flip marks flaky); notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (failed fetch read as unavailable); notes/items/doi-org-10-1145-2771783-2771784.md (never skip a failing test); notes/items/doi-org-10-1145-3476105.md (flake, red twice, setup failure apart); notes/items/gh-alibaba-aacr-bench.md (failures scored as found nothing; avoid); notes/items/gh-prime-radiant-inc-shepherd-pr.md (malformed is never green); notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md (push failure swallowed; avoid, inferred); notes/items/arxiv-org-abs-2404-13076.md (unexpected judge rows dropped uncounted; avoid); notes/items/arxiv-org-abs-2608-08311.md (below quorum no clean pass); notes/items/arxiv-org-abs-2604-20006.md (broad except cut three judges to one; avoid); notes/items/arxiv-org-abs-2509-14347.md (green without output is unmeasured); notes/items/gh-resharma-contextcov.md; notes/items/arxiv-org-abs-2603-23054.md
- notes/items/arxiv-org-abs-2604-20006.md: Memora: a wrong import caught by a broad except silently dropped the three-judge vote to one judge (the case to avoid)
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros: a multi-model review panel below quorum cannot record a clean pass
- notes/items/arxiv-org-abs-2404-13076.md: self-recognition code drops judge rows whose answer token is unexpected and does not count the drops (the case to avoid)
- notes/items/alignment-openai-com-scaling-code-verification.md: empty-verdict fallback
- notes/items/arxiv-org-abs-2412-02883.md: import error counted fail-before (the case to avoid)
- +15 more like these: notes/items/arxiv-org-abs-2603-03800.md; notes/items/gh-clirimajeti-agent-rules-bench.md, notes/items/mill-build-org-blog-4-flaky-tests-html.md, notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md (a green rerun marks the red; a linter crash is a note, not a pass; flakes get a policy, not a blocked merge); notes/items/gh-metr-task-standard.md; notes/items/gh-transluceai-docent.md (silent None; avoid); notes/items/gh-langchain-ai-open-swe.md (dead run closed neutral); notes/items/arxiv-org-abs-2606-07682.md (no verdict: failed run, retried); notes/items/arxiv-org-abs-2610-10961.md; notes/items/arxiv-org-abs-2604-04759.md (UNCLEAR outcome); notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md (one-commit flip marks flaky); notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (failed fetch read as unavailable); notes/items/doi-org-10-1145-2771783-2771784.md (never skip a failing test); notes/items/doi-org-10-1145-3476105.md (flake, red twice, setup failure apart); notes/items/gh-alibaba-aacr-bench.md (failures scored as found nothing; avoid); notes/items/gh-prime-radiant-inc-shepherd-pr.md (malformed is never green); notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md (push failure swallowed; avoid, inferred)

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b2: refined with Memora; widened from undecided cases to a degraded grading setup, the same harm (a confident verdict the grader cannot back)
- 2026-11-15 b3: refined with TellOnce; statement adds that an unknown never cancels an earlier fail; not_applicable is a further label
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; the positive case of a degraded grader failing loudly
- 2026-11-16 s2: hub review v2 applied (signed off): hub unchecked-verdicts, also misleading-scores
- 2026-11-16 b4: refined with ExecCritic; statement unchanged
- 2026-11-16 b4: refined with LLM Evaluators Recognize and Favor Their Own Generations; statement unchanged; silent drops of unparseable verdicts
- 2026-11-16 b4: refined with Silent Instrument Errors; statement unchanged; overlaps relation to check-the-scoring-instrument added
- 2026-11-16 b5: refined with agent-rules-bench; statement unchanged
- 2026-11-16 b7: underpowered-is-no-verdict attached (With Little Power Comes Great Responsibility); statement unchanged
- 2026-11-16 b7: withhold-headline-on-missing-pair attached (pi); statement unchanged
- 2026-11-16 b7: refined with Li Haoyi's flaky tests post; statement unchanged
- 2026-11-16 b8: overlaps relation to guard-fails-closed (ggshield pre-push reference); statement unchanged
2026-11-16 f-b7: 37% green-suite calculation added to the flaky tests line (verifier b7: the b7 log claimed it but the file lacked it); statement unchanged
- 2026-11-16 b9: refined with the Treeherder Confirm Failure note; statement unchanged; a passing rerun marks the red, never replaces it
- 2026-11-16 b12: defaulting-judge-passed-baselines (evidence+) attached; statement unchanged
- 2026-11-16 b13: refined with the rubric-supervised critic paper; statement unchanged (counted line)
- 2026-11-16 b13: conflicting-status-to-error-bucket (technique) attached from LoopsBench; statement unchanged
- 2026-11-16 b13: check-crash-goes-to-operator (technique) attached from the Gemini CLI hooks reference; statement unchanged
- 2026-11-16 b14: missing-verdict-pauses-not-rejects (technique) attached from pi-verified-goal; statement unchanged
- 2026-11-16 b14: tri-state-gate-result (technique) attached from the ExecCritic repo; statement unchanged
- 2026-11-16 b15: unparseable-output-is-error-not-zero (technique) attached from Parsimony; statement unchanged
- 2026-11-16 b15: flakiness-entropy-and-flip-rate (technique) attached from Apple's flaky-test ranking paper; statement unchanged
- 2026-11-16 b15: not-applicable-outside-denominator and judge-per-dimension-with-insufficient-label (techniques) attached from Arize's agent-evals tutorial; statement unchanged
- 2026-11-16 b16: expected-test-names-exactly-once (technique) attached from UTBoost; statement unchanged
- 2026-11-16 b20: Sources line on rerun-failures-on-same-code from the Chromium execution-failure flakiness paper; statement unchanged
- 2026-11-16 b20: list-checks-not-reviewed (technique) attached from Epoch AI's SWE-bench Verified review; statement unchanged
- 2026-11-16 b20: Sources line on named-infra-failure-classes from the agent stall-watchdog issue; statement unchanged
- 2026-11-16 b20: fail-loud-on-truncated-reply (technique) attached from UNCUT; statement unchanged
- 2026-11-16 b21: classify-repeats-before-comparing and error-moves-are-not-regressions (technique) attached from skeptic; statement unchanged
- 2026-11-16 b21: missing-stays-null (technique) attached from DSH harness evolution; statement unchanged
- 2026-11-16 b22: flag-passes-that-hit-stubs (technique) attached from jsdom; statement unchanged
- 2026-11-16 b22: Sources line on unparseable-output-is-error-not-zero and refined (counted line; one gloss shortened for room) from the METR Task Standard; statement unchanged
- 2026-11-16 b22: Sources line on tri-state-gate-result from lgtm-agent-eval-harness; statement unchanged
- 2026-11-16 b23: rerun-and-env-change-states (technique) attached from CPython regrtest; statement unchanged
- 2026-11-16 b24: refined with Docent (counted line); CIK-Bench and Silent Instrument Errors glosses shortened for room; statement unchanged
- 2026-11-16 b24: crash-read-as-failure (evidence+) attached from the fresh-flags audit; statement unchanged
- 2026-11-16 b25: Sources line on tri-state-gate-result from SWT-Bench; statement unchanged
- 2026-11-16 b25: refined with TDD-Bench Verified (counted line; one gloss shortened for room); statement unchanged
- 2026-11-16 b25: asymmetric-flake-rule (technique) and flagged-patches-mostly-uncertain (evidence+) attached from the PatchDiff study; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 7 lines counted
- 2026-11-16 b27: mutation-operator-declines-when-unsure (technique) attached from evalmut; statement unchanged
- 2026-11-16 b28: refined with Open SWE (counted line); statement unchanged
- 2026-11-16 b28: flakiness-as-k-of-n (technique) attached; statement unchanged
- 2026-11-16 b28: fixed-note-per-non-evidence-outcome (technique) attached; statement unchanged
- 2026-11-16 b28: evidence-predicate-judge (technique) attached; statement unchanged
- 2026-11-16 b32: refined with OpenAI's code-verification post (counted line); statement unchanged
- 2026-11-16 b33: refined with SWE-Marathon (counted line; two tail glosses shortened for room); statement unchanged
- 2026-11-16 b34: Implementations line from the cross-provider review study (counted in the overflow)
- 2026-11-16 b34: Implementations line from the Atlassian flakiness post (counted in the overflow); statement unchanged
- 2026-11-16 b34: Implementations line from the on-call kit rule that a missing signal is never green (counted in the overflow); statement unchanged
- 2026-11-16 f-b28: flakiness-as-k-of-n merged into rerun-failures-on-same-code, already a technique here (verifier b28, log 3638); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with the Ekstazi paper (counted line); statement unchanged
- 2026-11-16 b35: refined with the flaky-test survey (counted line); two glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b35: infra-failure-by-column (technique) attached from Spotify's flaky-test post; statement unchanged
- 2026-11-16 b36: refined with AACR-Bench (counted line); one older gloss shortened for room, wording only; statement unchanged
- 2026-11-16 b36: unknown-identity-read-as-reuse (evidence+) attached from psutil; statement unchanged
- 2026-11-16 b38: triage-red-test-by-ordered-rules (technique) attached from siftwise; statement unchanged
- 2026-11-16 b38: refined with shepherd-pr (counted line); statement unchanged
- 2026-11-16 b38: exit-codes-split-terminal-from-broken (technique) attached from shepherd-pr; statement unchanged
- 2026-11-16 b38: refined with protobuf's post-merge regeneration script (counted line); statement unchanged
- 2026-11-16 b38: busy-folder-was-a-leak (evidence+) attached from pytest's temp-dir code; statement unchanged
- 2026-11-16 b38: zero-file-id-is-unknown (technique) attached from pytest issue 11895; statement unchanged
- 2026-11-16 b38: evidence or technique attached from mu (see b38 log); statement unchanged
- 2026-11-16 b38: warn-when-check-sees-nothing (technique) attached from tach; statement unchanged
- 2026-11-16 f-b32: Firefox/mill/clirimajeti counted-entry gloss gets back 'not a blocked merge' (verifier b32, log 4243: the b32 trim cut another source's point); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: two-runs-paired-bootstrap-not-measured (technique) attached from the Kodus recall post; statement unchanged
- 2026-11-16 b39: refined with the Nx sync generators docs; statement unchanged
- 2026-11-16 b41: refined with the silent CI failures study; statement unchanged
- 2026-11-16 b41: refined with the ContextCov repo; statement unchanged
- 2026-11-16 b41: refined with the SCOUT flaky-triage paper; three-outcome-flake-record (technique) attached; statement unchanged
- 2026-11-16 f-m-b35: Memora, Ouroboros and self-recognition entries unfolded back to full lines, rewritten from their notes since the lane wording was folded away (verifier m-b35, log 5379); OpenAI code-verification and 2412-02883 entries written out as full lines with glosses unchanged so the counted line sits past the first 8; count +20 to +15; fail-loud-on-truncated-reply gained a Sources line (f-b37); statement unchanged
