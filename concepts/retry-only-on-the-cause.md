---
name: Retry on the failure's cause, and only if the world has not moved
aliases: [retry classification, superseded-run guard, self-inflicted retry loop]
kind: principle
parent: null
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: bind-check-to-hash, type: borrows_from, why: "a failure belongs to the state it was about; a retry after that state moved acts on a void result"}
  - {to: limits-outside-the-agent, type: bounds, why: "a retry budget caps a loop that causes its own failures but does not fix it"}
  - {to: spend-before-the-run, type: overlaps, why: "shared: a restart can cost more than the failure it answers; differs: that idea is about stopping a live run on a prediction"}
---
An automatic retry classifies the failure from the evidence, not a status word, and check that the world has not moved before retrying. Otherwise retries can cause the failures they answer, and a bigger budget only lengthens the loop.

## Implementations
- notes/items/docs-github-com-en-actions-writing-workflows-choosing-what-your-workflow-does-co.md: a CI waiter re-ran any cancelled run without failed jobs as a capacity cancel; reruns of superseded runs cancelled newer runs (the case to avoid)
- bound: notes/items/go-dev-wiki-watchflakes.md: one rerun can hide a real intermittent break; a race failing half the time passes its rerun half the time (inferred arithmetic)
- bound: notes/items/gh-gradle-test-retry-gradle-plugin.md: each extra retry round raises the chance a real intermittent bug passes, so more than one re-run is avoided (unmeasured)
- notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md: no automatic retry; a person reads each failure before retrying, and flakes are filed as issues by class and fixed, never quarantined (unmeasured)
- +26 more like these: notes/items/arxiv-org-abs-2602-02307.md; notes/items/arxiv-org-abs-2504-16777.md; notes/items/abseil-io-resources-swe-book-html-ch23-html.md; notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md (per-execution flakiness); notes/items/aider-chat-docs-usage-lint-test-html.md (exit code as the only signal); notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md (failed reruns prove nothing); notes/items/nodejs-org-api-process-html-a-note-on-process-io.md (output size before timeout, unmeasured); notes/items/gh-actions-runner-images-blob-main-images-windows-scripts-build-configure-window.md (fix the cause, inferred); notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md (retry-only is no fix, inferred); notes/items/arxiv-org-abs-2310-12132.md (timeout hides the bound, unmeasured); notes/items/gh-ethz-spylab-agentdojo.md (retry on empty output, avoid); notes/items/gh-openai-symphony.md; notes/items/gh-python-cpython-blob-main-lib-test-support-os-helper-py.md (long budgets hide holders); notes/items/gh-langchain-ai-open-swe.md; notes/items/gh-nodejs-node-blob-main-test-common-index-js.md (keep_retrying, 99 reruns; avoid); notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md (auto-retry hides regressions; avoid); notes/items/arxiv-org-abs-2310-12132.md (unmeasured); notes/items/gh-datadog-dd-trace-js.md (passed-but-flaky hides failures; avoid); notes/items/gh-golang-go-blob-master-src-testing-testing-go.md (unmeasured); notes/items/gh-max-sixty-worktrunk.md; notes/items/gh-isaacs-rimraf.md; notes/items/gh-tach-org-tach.md (cached red; avoid, inferred); notes/items/nodejs-org-api-child-process-html-spawning-bat-and-cmd-files-on-windows.md (launch failure filed as defect, unmeasured); notes/items/gh-gradle-test-retry-gradle-plugin.md (retry alone is not a fix, unmeasured); notes/items/hackthology-com-flake-aware-culprit-finding-html.md; notes/items/mediatum-ub-tum-de-doc-1730194-1730194-pdf.md (escalating reruns hide more faults, unmeasured)
- +27 more like these: notes/items/arxiv-org-abs-2602-02307.md; notes/items/arxiv-org-abs-2504-16777.md; notes/items/abseil-io-resources-swe-book-html-ch23-html.md; notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md (per-execution flakiness); notes/items/aider-chat-docs-usage-lint-test-html.md (exit code as the only signal); notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md (failed reruns prove nothing); notes/items/nodejs-org-api-process-html-a-note-on-process-io.md (output size before timeout, unmeasured); notes/items/gh-actions-runner-images-blob-main-images-windows-scripts-build-configure-window.md (fix the cause, inferred); notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md (retry-only is no fix, inferred); notes/items/arxiv-org-abs-2310-12132.md (timeout hides the bound, unmeasured); notes/items/gh-ethz-spylab-agentdojo.md (retry on empty output, avoid); notes/items/gh-openai-symphony.md; notes/items/gh-python-cpython-blob-main-lib-test-support-os-helper-py.md (long budgets hide holders); notes/items/gh-langchain-ai-open-swe.md; notes/items/gh-nodejs-node-blob-main-test-common-index-js.md (keep_retrying, 99 reruns; avoid); notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md (auto-retry hides regressions; avoid); notes/items/arxiv-org-abs-2310-12132.md (unmeasured); notes/items/gh-datadog-dd-trace-js.md (passed-but-flaky hides failures; avoid); notes/items/gh-golang-go-blob-master-src-testing-testing-go.md (unmeasured); notes/items/gh-max-sixty-worktrunk.md; notes/items/gh-isaacs-rimraf.md; notes/items/gh-tach-org-tach.md (cached red; avoid, inferred); notes/items/nodejs-org-api-child-process-html-spawning-bat-and-cmd-files-on-windows.md (launch failure filed as defect, unmeasured); notes/items/gh-gradle-test-retry-gradle-plugin.md (retry alone is not a fix, unmeasured); notes/items/arxiv-org-abs-2003-11772.md (rerun once, split by cause, inferred); notes/items/arxiv-org-abs-2509-14347.md; notes/items/arxiv-org-abs-2603-23054.md
- notes/items/nodejs-org-api-child-process-html-spawning-bat-and-cmd-files-on-windows.md: file a deterministic launch failure (spawn ENOENT, EINVAL) as a defect, not a flake (unmeasured)
- notes/items/gh-gradle-test-retry-gradle-plugin.md: the README says retry alone is not a fix; it must go with tracking and fixing flakes (unmeasured)
- notes/items/aider-chat-docs-usage-lint-test-html.md: exit code as the only signal
- notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md: failed reruns prove nothing
- +19 more like these: notes/items/arxiv-org-abs-2602-02307.md; notes/items/arxiv-org-abs-2504-16777.md; notes/items/abseil-io-resources-swe-book-html-ch23-html.md; notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md (per-execution flakiness); notes/items/nodejs-org-api-process-html-a-note-on-process-io.md (output size before timeout, unmeasured); notes/items/gh-actions-runner-images-blob-main-images-windows-scripts-build-configure-window.md (fix the cause, inferred); notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md (retry-only is no fix, inferred); notes/items/arxiv-org-abs-2310-12132.md (timeout hides the bound, unmeasured); notes/items/gh-ethz-spylab-agentdojo.md (retry on empty output, avoid); notes/items/gh-openai-symphony.md; notes/items/gh-python-cpython-blob-main-lib-test-support-os-helper-py.md (long budgets hide holders); notes/items/gh-langchain-ai-open-swe.md; notes/items/gh-nodejs-node-blob-main-test-common-index-js.md (keep_retrying, 99 reruns; avoid); notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md (auto-retry hides regressions; avoid); notes/items/gh-datadog-dd-trace-js.md (passed-but-flaky hides failures; avoid); notes/items/gh-golang-go-blob-master-src-testing-testing-go.md (unmeasured); notes/items/gh-max-sixty-worktrunk.md; notes/items/gh-isaacs-rimraf.md; notes/items/gh-tach-org-tach.md (cached red; avoid, inferred)

## History
- 2026-11-16 b7: created from the GitHub Actions concurrency docs and incident analysis; status-word-hides-cause, self-inflicted-retry-failures and superseded-tip-guard attached
- 2026-11-16 b7: bounded with Li Haoyi's flaky tests post; statement unchanged; retry-known-flakes-on-clean-machine attached
- 2026-11-16 b8: refined with Go's watchflakes; statement unchanged; bound on single reruns
2026-11-16 f-b7: flaky tests bound line removed (verifier b7: a same-conditions retry failing twice agrees with the idea and duplicated retry-known-flakes-on-clean-machine); moved there as a Sources note; statement unchanged
- 2026-11-16 b9: half-pass-earns-flake-mark (evidence+) and flag-unseen-failure-lines (technique) attached from the Treeherder Confirm Failure note; statement unchanged
- 2026-11-16 b9: refined with the Gradle test-retry plugin; statement unchanged; retry-counts-only-if-rerun-ran attached
- 2026-11-16 b9: refined with the rustc-dev-guide CI page; statement unchanged
- 2026-11-16 b10: overlaps relation to spend-before-the-run (continue-or-restart paper); statement unchanged
- 2026-11-16 b10: refined with the Node batch-file spawning docs; statement unchanged
- 2026-11-16 b10: refined with the Node process I/O docs; statement unchanged
- 2026-11-16 b11: refined with the runner-images Defender script; statement unchanged
- 2026-11-16 b12: refined with DeFlaker; rerun-kind-not-count and coverage-flake-labels-accurate (evidence+), label-flake-by-changed-code-coverage and record-which-rerun-turned-green (techniques) attached; statement unchanged
- 2026-11-16 b12: refined with aider's lint and test loop; statement unchanged
- 2026-11-16 b13: refined with the rubric-supervised critic paper; statement unchanged (counted line)
- 2026-11-16 f-b12: Node process-io tail entry regains its '(unmeasured)' marker (verifier b12: the DeFlaker refine dropped it to fit the cap); statement unchanged
- 2026-11-16 b14: stop-on-repeated-failure-signature (technique) attached from Taskmaster; statement unchanged
- 2026-11-16 b14: dedupe-feedback-by-signature (technique) attached from Agent Orchestrator; statement unchanged
- 2026-11-16 f-b13: rubric-supervised critic tail entry removed (verifier b13: a critic's labelling rubric involves no retry decision, and the b13 log itself said no idea covers it); statement unchanged
- 2026-11-16 b15: flaky-tests-hid-product-bugs (evidence+) attached from Kong's flaky-test post; statement unchanged
- 2026-11-16 b15: refined with Ronacher's The Coming Loop (counted line); statement unchanged
- 2026-11-16 b15: cross-commit-flips-no-better-than-rule (evidence+) attached from Apple's flaky-test ranking paper; statement unchanged
- 2026-11-16 b16: refined with the computational-resources flaky-test study (counted line); tag-timing-failures-load-bound (technique) attached; statement unchanged
- 2026-11-16 b20: refined with the Chromium execution-failure flakiness paper; flaky-tests-also-reveal-faults and fault-tests-lack-flake-history (evidence+) attached; statement unchanged
- 2026-11-16 b20: four +more summaries tightened to fit the body cap; no source dropped
- 2026-11-16 b20: blind-retries-of-stalled-agent (evidence+) and reissue-dropped-turn-capped (technique) attached from the agent stall-watchdog issue; statement unchanged
- 2026-11-16 b21: refined with AgentDojo; statement unchanged
- 2026-11-16 b22: guarded-rerun-green-rate-rise and first-match-regex-misclassified-failure (evidence+), guarded-failed-part-rerun (technique) attached from Node.js reliability reports; statement unchanged
- 2026-11-16 b22: refined with Symphony (counted line); statement unchanged
- 2026-11-16 b23: wait-only-on-accepted-delete (technique) attached from CPython os_helper; statement unchanged
- 2026-11-16 b23: refined with CPython os_helper (counted line); GitHub Actions line shortened for room, content kept; statement unchanged
- 2026-11-16 f-b22: guarded-rerun-green-rate-rise (evidence+) detached (verifier b22, log 2780: a per-attempt green rate rises with reruns themselves, so it does not bear on retrying by cause); statement unchanged
- 2026-11-16 b24: pause-on-auth-and-quota-errors (technique) attached from hone; statement unchanged
- 2026-11-16 b28: refined with Open SWE (counted line); statement unchanged
- 2026-11-16 b28: wait-on-events-not-timers (technique) attached; statement unchanged
- 2026-11-16 b28: refined with Node's test runner (counted line); statement unchanged
- 2026-11-16 b32: refined with the Google SWE book ch. 23 (counted line); statement unchanged
- 2026-11-16 b32: retry-ten-times-to-label-flakes (technique) attached from Predictive Test Selection; statement unchanged
- 2026-11-16 b32: refined with Systemic Flakiness (counted line); report-co-failing-tests-together (technique) attached; statement unchanged
- 2026-11-16 b32: refined with Flaky Builds in GitHub Actions (counted line); most-ci-reruns-were-flaky (evidence+) and known-flake-pattern-table (technique) attached; statement unchanged
- 2026-11-16 f-b28: wait-on-events-not-timers detached and marked dropped (verifier b28, log 3636): not a way to carry out this idea; statement unchanged
- 2026-11-16 f-b28: Node test/common counted entry marked '(keep_retrying, 99 reruns; avoid)' (verifier b28, log 3640): it was logged as the case to avoid but added bare; statement unchanged
- 2026-11-16 f-b28: three counted-entry glosses shortened for room (wording only); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with Spotify's flaky-test post (counted line); four glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b36: retry-only-unsent-requests (technique) attached from pi-subagents-lite; statement unchanged
- 2026-11-16 b36: refined with dd-trace-js (counted line; two older glosses shortened for room, wording only); repeat-new-tests-before-merge (technique) attached; statement unchanged
- 2026-11-16 b36: refined with Go testing.removeAll (counted line; two older glosses shortened for room, wording only); bounded-jittered-retry and retry-only-cited-error-codes (technique), retry-missed-persistent-hold (evidence+) attached; statement unchanged
- 2026-11-16 b37: refined with rimraf (counted line); cleanup-failure-code-to-cause and retry-delete-only-transient-own-path (techniques) attached; statement unchanged
- 2026-11-16 b37: refined with worktrunk (counted line; DeFlaker gloss shortened for room, wording only); terminal-verdicts-only-ci-consumer (technique) attached; statement unchanged
- 2026-11-16 b38: unbounded-compaction-retries-filled-disk (evidence+) attached from the Codex session-log growth issue; statement unchanged
- 2026-11-16 b38: triage-red-test-by-ordered-rules (technique) attached from siftwise; statement unchanged
- 2026-11-16 b38: apparent-flake-was-data-bug (evidence+) attached from CPython's CI change router; statement unchanged
- 2026-11-16 b38: retry-only-failed-tests-with-caps (technique) attached from Captain; statement unchanged
- 2026-11-16 b38: refined with tach (counted line); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: targeted-retries-cut-flaky-red-builds and targeted-retries-caught-more-flakes (evidence+) and three-cause-targeted-retries (technique) attached; statement unchanged
- 2026-11-16 b39: refined with the flake-aware culprit finding paper (counted line); flake-aware-culprit-search (technique), many-breakages-had-no-culprit, flake-aware-beat-bisection, flake-history-top-revert-feature and main-ci-reds-rerun-green (evidence+) attached; statement unchanged
- 2026-11-16 b39: refined with the flaky-test cost case study (counted line); reruns-mostly-reconfirmed-real-failures (evidence+) attached; statement unchanged
- 2026-11-16 b39: pass-fail-pass-across-main-commits (technique) attached from Mill's selective-testing post; statement unchanged
- 2026-11-16 b41: refined with the Travis CI restarted-builds study; restart-flip-rate-by-cause and restarted-prs-merged-slower (evidence+) attached; statement unchanged
- 2026-11-16 b41: refined with the silent CI failures study; green-ci-reruns-cost-compute (evidence+) and rerun-proves-it-ran-what-failed (technique) attached; statement unchanged
- 2026-11-16 b41: refined with the SCOUT flaky-triage paper; rerun-threshold-from-costs and budget-corrected-flake-labels (techniques), budget-correction-cut-triage-cost (evidence+) attached; statement unchanged
- 2026-11-16 f-m-b35: nodejs child-process and Gradle README entries unfolded back to full lines, and the 2310-12132 lane copy '(unmeasured)' removed so it is listed once (verifier m-b35, log 5389); 'unmeasured' hedges on the process-io and 2310-12132 glosses confirmed present (verifier b35, log 4815); count +24 to +21; statement unchanged
- 2026-11-16 f-m-b35: aider and DeFlaker counted entries written out as full lines with glosses unchanged, so the counted line sits past the first 8 and no gloss is shortened for room; count +21 to +19
