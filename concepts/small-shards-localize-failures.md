---
name: Smaller parts can help a failure point to its cause
aliases: [shard by owner]
kind: tradeoff
parent: null
theme: verification
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: keep-refactors-apart-from-fixes, type: overlaps, why: "shared: both can split a change by part; differs: that one separates unrelated refactoring from a fix where that helps review"}
  - {to: fork-state-per-stage, type: overlaps, why: "shared: isolate parts so one failure does not blur another; differs: that one splits stages of a run, this splits one change"}
  - {to: small-diffs-for-review, type: overlaps, why: "shared: a large change can be split into smaller parts where that helps; differs: that one lets review see the bug, this one makes a test failure point to its cause"}
---
Focused tests and dividing a change can help a failure point to the part that caused it, at the cost of more runs. Passing parts do not prove their combination, so the assembled result is still checked.

## Implementations
- bound: notes/items/docs-mergify-com-merge-queue-two-step.md: a bisection that re-runs only the previously failed tests assumes a subset passes when the superset passed; order dependence and flakes break that
- notes/items/ghuntley-com-ralph.md: the Ralph prompt tells the agent to fix unrelated failing tests as part of its change, which widens its scope (the case to avoid, the note's opinion)
- notes/items/gh-chenyi6758-source-mutest.md: mutest deletes the whole generated test file when one test fails on the original, discarding good tests; per-test checks would be cheaper (the case to avoid; unmeasured)
- notes/items/gh-huangd1999-agentcoder.md: AgentCoder scores each build pass or fail per whole test set, so one wrong assert discards nine good ones and tester error mixes with builder error; grade per assert (the case to avoid; unmeasured)
- notes/items/sourcegraph-com-blog-large-scale-code-changes.md: Google's Rosie shards a large change by ownership and runs each shard through its own test pipeline (unmeasured)
- notes/items/gh-gastownhall-gastown.md: a batch merge queue runs gates on the stack tip, retries once for flaky tests, then bisects to isolate the failing request (unmeasured)
- notes/items/abseil-io-resources-swe-book-html-ch22-html.md: the chapter: shards split by project and ownership are tested, reviewed and submitted alone, with dependent edits kept in one shard
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: post-submit testing batches changes and splits a failing batch to find the culprit (unmeasured)
- +6 more like these: notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/ona-com-stories-knip-automation.md; notes/items/uber-com-us-en-blog-ai-code-cleanup.md; notes/items/doi-org-10-1145-3302424-3303970.md; notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md; notes/items/docs-mergify-com-merge-queue-two-step.md
- notes/items/abseil-io-resources-swe-book-html-ch22-html.md: "cattle versus pets": a failing shard is dropped cheaply and the tool remakes it, rather than repairing it by hand (unmeasured)
- notes/items/ona-com-stories-knip-automation.md: hand-run bulk dead-code cleanups gave big changes that were risky, slow to review and went stale; one finding per automated change replaced them (unmeasured)
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: any failed check abandons the generated change before a person sees it, rather than patching it (unmeasured)
- notes/items/doi-org-10-1145-3302424-3303970.md: batching many changes into one CI run fails more as batches grow and needs someone to split failing batches (unmeasured in the note)
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: changes estimated over 1,000 lines, tests included, are split recursively into sub-issues with a dependency graph (unmeasured)
- notes/items/docs-mergify-com-merge-queue-two-step.md: a merge queue tests several queued changes in one run and, on failure, bisects into cumulative prefixes, recursing into the first failing part with a cap on rounds

## History
- 2026-11-16 b12: created from Sourcegraph's large-scale changes post (Google SWE book ch. 22); no idea covers splitting one change to attribute failures
- 2026-11-16 b14: whole-module-beat-per-function (evidence-) attached from Commit0: smaller units of generation also cost quality, not only test runs; statement unchanged
- 2026-11-16 f-b14: whole-module-beat-per-function detached and moved to the new idea generation-unit-size-matters (verifier b14: the finding is about the unit of generation, not sharding a change for testing); statement unchanged
- 2026-11-16 b31: refined with Gas Town; statement unchanged
- 2026-11-16 b32: refined with the Google SWE book ch. 22 (two lines); statement unchanged
- 2026-11-16 b32: refined with the Google SWE book ch. 23; statement unchanged
- 2026-11-16 b32: split-work-against-reference-oracle (technique) attached from the C compiler post; statement unchanged
- 2026-11-16 b40: refined and bounded with Ona's Knip automation post; one-root-finding-per-change (technique) attached; statement unchanged
- 2026-11-16 b40: bounded with Tian Pan's merge-queue post; statement unchanged
- 2026-11-16 b40: refined with Uber's AutoClean post (overflow line); statement unchanged
- 2026-11-16 b44: refined with the SubmitQueue paper; statement unchanged
- 2026-11-16 b44: bisect-then-repeat-suspect (technique) attached from Dropbox's Athena post; statement unchanged
- 2026-11-16 b45: Implementations line from Google's code review guide; statement unchanged
- 2026-11-16 f-b40: bound line from ona-com-stories-knip-automation removed (verifier b40, log 5722): the bound is the note author's inference about a project's lane costs, held as an applies line; statement unchanged
- 2026-11-16 f-b40: bound line from tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck removed (verifier b40, log 5796): the scale bound is drawn from a project's landing rate, inferred; the post states no threshold; statement unchanged
- 2026-11-16 f-b45: Google eng-practices line removed (verifier b45, log 6604): the small-change rule serves review size, not failure attribution; statement unchanged
- 2026-11-16 b52: refined with the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 b64: refined with the CodeHealth token-cost study; statement unchanged
- 2026-11-16 b64: bundled-ci-change-two-fail-open-bugs (evidence+) attached from the Zed CI refactor study; statement unchanged
- 2026-11-16 b65: overlaps relation to the new idea small-diffs-for-review; statement unchanged
- 2026-11-16 b65: refined and bounded with Mergify's two-step CI docs; statement unchanged
- 2026-11-17 b70: refined with mutest; statement unchanged
- 2026-11-17 b70: refined with the AgentCoder repo; statement unchanged
- 2026-11-17 f-b64: CodeHealth line moved to the new idea keep-refactors-apart-from-fixes (verifier b64, log 9907): the authors' reason does not involve localizing failures; statement unchanged
- 2026-11-17 f-b64: bundled-ci-change-two-fail-open-bugs detached, moved to guard-fails-closed (verifier b64, log 9966); statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: metadata aligned with the approved verification/8 (review/verification-8-metadata-2026-11-26.json): relation why (to keep-refactors-apart-from-fixes); relation why (to small-diffs-for-review)
- 2026-11-26 p: owner accepted proposal small-shards-localize-failures@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-10-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
