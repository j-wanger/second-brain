---
name: Judge a check by whether its findings get acted on
aliases: [effective false positive, not-useful rate, check probation]
kind: principle
parent: note-is-a-bet
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: enforce-advice-at-action-points, type: supports, why: "a check placed where work happens is what gets acted on; this judges whether it was"}
  - {to: exceptions-retire-by-check, type: overlaps, why: "shared: entries in a rule or check list retire by a stated, checked condition; differs: here the condition is the measured rate of unacted findings"}
---
Applied to checks: count a finding nobody acts on as a false positive, whether or not it is technically right. Track that rate per check, and reword, demote or retire checks whose findings go unacted.

## Implementations

- notes/items/doi-org-10-1145-3188720.md: Google judges each analyzer by defects fixed, not reported; a Not useful click files a bug to the check's owner, and a high not-useful rate puts it on probation
- bound: notes/items/doi-org-10-1145-3188720.md: when the reader is a model, acted-on is a weak signal, since agents tend to act on most feedback (the note's inference, unmeasured)
- notes/items/arxiv-org-abs-2307-00714.md: where true positives are rare, even a fairly precise detector raises mostly false alerts, and a hook that cries wolf teaches bypass (base-rate inference, unmeasured)
- notes/items/gh-reviewdog-reviewdog.md: linters on legacy code flood untouched lines and get ignored or switched off; reporting only findings the current change introduced keeps them adoptable (unmeasured)
- notes/items/arxiv-org-abs-2102-11378.md: Google's mutation testing surfaces only mutants a reviewer would act on, since noisy findings make developers opt out
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench's online precision for a code reviewer is the addressed rate, the share of comments the author acted on
- notes/items/gh-nodejs-reliability.md: a green-rate line needs a rule acting on it, unmeasured
- notes/items/gh-neu-se-llmorpheus.md: trivial mutants nobody acts on (the case to avoid)
- +7 more like these: notes/items/docs-github-com-en-copilot-concepts-agents-copilot-memory.md (lookup tool, unmeasured); notes/items/arxiv-org-abs-2501-15134.md; notes/items/alignment-openai-com-scaling-code-verification.md (precision over recall; separate training and human-facing verifiers; unmeasured); notes/items/abseil-io-resources-swe-book-html-ch23-html.md (a flaky failure is a spurious page; flake-load arithmetic, unmeasured); notes/items/gh-binwiederhier-ntfy.md (push only a few events, unmeasured); notes/items/cursor-com-blog-building-bugbot.md (per-rule acceptance rate; counts beside it, inferred); notes/items/doi-org-10-1109-icse-seip-2017-16.md (value is clean transitions)
- +3 more from lanes b39-b42 (listed without their own line): notes/items/arxiv-org-abs-2603-00822.md (one flag in six false, inferred); notes/items/arxiv-org-abs-2607-03316.md (developer replies); notes/items/arxiv-org-abs-2610-06193.md (idle guards cut)
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: inaccurate notifications train people to ignore them, automatic decisions end arguments, and an opaque bot drew doubt that it did anything (the post's lessons, unmeasured)
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD forces a minimum finding count on one reviewer, producing findings triage must then reject (the case to avoid, unmeasured)
- notes/items/gh-changesets-changesets.md: changesets docs call blocking a merge on a missing change file not recommended and prefer a bot comment; an empty escape would likely become boilerplate (unmeasured)
- notes/items/gh-kornysietsma-tool-gate-hook.md: a hook that returns ask never learns the person's answer, so overrides cannot be counted; record each gate's outcome, not only its decision (inferred)
- notes/items/gh-nodejs-node-issues-31710.md: a general rule on import(variable) would fire on correct code holding URLs in variables, so the check keeps only the two shapes that failed
- notes/items/news-ycombinator-com-item-id-50366117.md: a reviewer almost always finds something wrong (self-report, unmeasured)
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: a finding counts as acted on when the item's next revision changes the file it names, matched by path, no model judge (the note's proposal)
- notes/items/gh-fallow-rs-fallow.md: fallow kept only three review-brief categories with a deterministic signal and cut four as confirmed noise, so its type cannot represent them (unmeasured, no counts given)
- notes/items/red-anthropic-com-2026-property-based-testing.md: an agentic property-testing bug finder found volume easy and precision hard, so results are reported as the share of reports valid and the share worth reporting to maintainers
- notes/items/testsmells-org.md: later work, as the note recalls, found test-smell detectors disagree and developers often do not see flagged smells as problems (recalled, unverified)
- notes/items/anthropic-com-engineering-claude-code-best-practices.md: a reviewer asked to find problems always finds something, and fixing every finding adds needless abstraction and tests for impossible cases; review the diff against the spec and skip style (vendor judgement, unmeasured)
- notes/items/gh-godagoo-slopcheck-deslop.md: the erosion Stop hook always exits 0 and only reports, since a signal that halts work gets disabled (author's rationale, unmeasured)
- notes/items/gh-anthropics-claude-code-security-review.md: a model security-review action treats alert fatigue, not detection, as the problem: most of its code cuts plausible but low-value findings (unmeasured)
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes' review prompt requires each finding to give a concrete sequence in intended usage, not a hypothetical path (unmeasured)
- notes/items/code-claude-com-docs-en-monitoring-usage.md: a deny-only guard shows no prompt, so telemetry never records a human override of it; counting overrides needs the transcript (inferred)
- notes/items/code-claude-com-docs-en-monitoring-usage.md: hook telemetry names the matcher, not the command, so it cannot say which of several hooks refused; a per-check count needs the guard's own record (the case to avoid)
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: log each checker finding with observable signals and its outcome, confirmed or dropped, so the record gives per-category precision for a model checker (the note's application, unmeasured)
- notes/items/gh-jhonatanmizu-snuts-js.md: coarse smell rules (any if in the file, any block over 13 statements, titles of two words or fewer) would fire often and mean little on agent tests; scope each rule to test bodies (inferred)
- notes/items/arxiv-org-abs-2603-11078.md: developers abandon review bots when most comments are noise, so a reviewer is judged on noise beside recall; the note proposes a noise rate beside every catch rate (unmeasured)
- notes/items/arxiv-org-abs-2602-22124.md: requested, acted-on help beat pushed help, and removing loops alone did not raise solve rate, so tester feedback is scored by whether the builder acted on it (unmeasured proposal)

## History
- 2026-11-16 b11: created from Lessons from Building Static Analysis Tools at Google; child of note-is-a-bet
- 2026-11-16 b12: refined with the secret-detection tools study; secret-scanners-mostly-false-alarms attached; statement unchanged
- 2026-11-16 b12: refined with ntfy; statement unchanged
- 2026-11-16 f-b11: per-project settings line removed (verifier b11: consistent views of findings is not judging a check by action); statement unchanged
- 2026-11-16 b14: per-check-run-log (technique) attached from claudekit; statement unchanged
- 2026-11-16 b14: required-findings-only-reach-worker (technique) attached from Agent Orchestrator; statement unchanged
- 2026-11-16 b14: refined with reviewdog; statement unchanged
- 2026-11-16 b14: diff-filter-scope, fail-level-on-reported-findings, finding-fingerprint-tuple and one-finding-schema (techniques) attached from reviewdog; statement unchanged
- 2026-11-16 b22: unenforced-target-never-met and auto-report-issues-unread (evidence+) attached and refined from Node.js reliability reports; statement unchanged
- 2026-11-16 b25: refined with Practical Mutation Testing at Scale; unproductive-mutants-majority, arid-rules-raised-productivity, mutants-per-change-cut, mutant-productivity-by-operator and context-selection-raised-fix-rate (evidence+), arid-node-suppression, diff-scoped-covered-mutants and finding-feedback-links (technique) attached; statement unchanged
- 2026-11-16 b25: acceptance-varies-by-team (evidence-) attached from ACH; statement unchanged (it prescribes a rule; the limit is that the acted-on rate also reflects the reader)
- 2026-11-16 b28: refined with the LLMorpheus repo; statement unchanged
- 2026-11-16 b28: skip-trivial-code-from-mutation (technique) attached; statement unchanged
- 2026-11-16 b29: refined with ReviewBench; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: refined with the Copilot Memory docs (counted line); statement unchanged
- 2026-11-16 b32: refined with the Google SWE book ch. 23 (counted line); flake-rate-sets-noise-load (evidence+) and gate-membership-by-catches (technique) attached; statement unchanged
- 2026-11-16 b32: refined with OpenAI's code-verification post (one line, one counted); review-comment-action-rate (evidence+), review-comment-expected-value and flag-only-fixable-introduced-bugs (technique) attached; statement unchanged
- 2026-11-16 b32: failure-history-best-predictor (evidence+) attached from Predictive Test Selection; statement unchanged
- 2026-11-16 b32: refined with BitsAI-CR (counted line); review-filter-traded-recall and pruning-ignored-rules-raised-action (evidence+), outdated-rate-from-version-control and rule-blocker-and-comment-dedupe (technique) attached; statement unchanged
- 2026-11-16 b32: llm-review-resolution-below-human and actionability-filter-beat-llm-judge (evidence+) attached from RovoDev Code Reviewer; statement unchanged
- 2026-11-16 b34: Implementations lines from the Bugbot post (per-rule acceptance rate; counts beside the rate), counted in the overflow; statement unchanged
- 2026-11-16 f-b28: skip-trivial-code-from-mutation merged into arid-node-suppression, already a technique here (verifier b28, log 3675); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: secret-hook-blocks-mostly-false-alarms and subcommand-parser-cut-false-blocks (evidence+), label-each-guard-refusal and check-command-per-subcommand (technique) attached from the PreToolUse secret-hook post; statement unchanged
- 2026-11-16 b35: severity-by-cost-of-miss (technique) attached from GitLab's changelog docs; statement unchanged
- 2026-11-16 b35: refined with the TAP paper (counted line); one gloss shortened for room; statement unchanged
- 2026-11-16 b35: published-flake-table-cut-flakiness (evidence+) attached from Spotify's flaky-test post; statement unchanged
- 2026-11-16 b36: agent-review-precise-pipeline-broad (evidence+) attached from AACR-Bench; statement unchanged
- 2026-11-16 b36: guard-holds-mostly-scratch-deletes (evidence+) attached from pi-warden; statement unchanged
- 2026-11-16 b36: curator-proposals-never-applied and path-check-flags-all-false (evidence+) attached from the AGENTS.md curator issue; statement unchanged
- 2026-11-16 b38: label-sampled-hits-fix-fp-classes (technique) attached from aislop; statement unchanged
- 2026-11-16 f-b32: SWE book ch. 23 counted entry gains its flake-load arithmetic as an unmeasured note, replacing the dropped finding flake-rate-sets-noise-load (verifier b32, logs 4229 and 4233: calculations from assumed rates are not measurements); statement unchanged
- 2026-11-16 f-b32: OpenAI code-verification counted entry gains 'separate training and human-facing verifiers', moved from a Sources line on place-checks-by-false-positive-bar (verifier b32, log 4238); Google, reviewdog and ReviewBench lines reworded shorter, content kept; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: prose-regex-linter-false-positive-tax (evidence+) attached from ctxlint; statement unchanged
- 2026-11-16 b39: reasoned-suppressions-unfired-rules (technique) attached from ctxlint; statement unchanged
- 2026-11-16 b41: refined with the ContextCov paper; statement unchanged
- 2026-11-16 b40: in-source-suppression-raised-pass-rate (evidence+) attached from Slack's flaky-test post; statement unchanged
- 2026-11-16 b42: refined with the review-comment reply study (counted line); statement unchanged
- 2026-11-16 b42: refined with the repository-rule compliance benchmark (counted line); statement unchanged
- 2026-11-16 f-m-b35: ReviewBench entry unfolded back to its full line (verifier m-b35, log 5371); nodejs-reliability and llmorpheus entries written out as full lines with glosses unchanged so the counted line sits past the first 8; count +10 to +7; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 3 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: evidence attached from ChromiumOS repohooks; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code team's code review post; statement unchanged
- 2026-11-16 b44: refined with Dropbox's Athena post; report-failure-after-rerun (technique) attached; statement unchanged
- 2026-11-16 b44: ration-nudges (technique) attached from the NudgeBot paper; statement unchanged
- 2026-11-16 b44: ration-push-notifications (technique) attached from Agent of Empires; statement unchanged
- 2026-11-16 b45: Implementations line from BMAD-METHOD
- 2026-11-16 b45: Implementations line from changesets
- 2026-11-16 b46: refined with tool-gate-hook; gate-audit-line-per-call (technique) and regex-gate-fires-on-message-text (evidence+) attached; statement unchanged
- 2026-11-16 b46: refined with Node issue 31710; statement unchanged
- 2026-11-16 b48: refined with the HN agentic-setup thread; statement unchanged
- 2026-11-16 b48: refined with Tenki's per-bug reviewer benchmark; statement unchanged
- 2026-11-16 b54: pseudo-tested-signal-partly-acted (evidence+) attached from the pseudo-tested methods study; statement unchanged
- 2026-11-16 f-b48: HN 50366117 line: 'whatever it is shown' removed (verifier b48, log 7127); statement unchanged
- 2026-11-16 b57: refined with fallow; statement unchanged
- 2026-11-16 b58: refined with the Anthropic red team property-based testing post; statement unchanged
- 2026-11-16 b58: refined with the testsmells.org catalogue; statement unchanged
- 2026-11-16 b58: refined with the Claude Code best practices page; statement unchanged
- 2026-11-16 b60: refined with slopcheck-deslop; statement unchanged
- 2026-11-16 b63: missing-path-check-mostly-false-alarms (evidence+) attached from GitHub's Copilot memory post; statement unchanged
- 2026-11-16 b64: chars-per-token-prose-test (technique) attached from the Betterleaks code study; statement unchanged
- 2026-11-16 b65: refined with Claude Code's monitoring docs (two lines); guard-log-record-shape (technique) attached; statement unchanged
- 2026-11-16 b66: refined with the post on asking an LLM for confidence; statement unchanged
- 2026-11-16 f-b62: RevMate Implementations line removed (verifier b62, log 9513): the argued acted-on rate is the note author's inference, and the measured rate is already attached as generated-review-comments-rarely-published; statement unchanged
- 2026-11-17 b70: refined with SNUTS.js; statement unchanged
- 2026-11-17 f-b63: missing-path-check-mostly-false-alarms detached (verifier b63, log 9859): project measurement, kept only in consumption; statement unchanged
- 2026-11-17 b74: refined with CR-Bench; find-missed-round-traded-noise-for-recall and review-comment-three-way-labels attached; statement unchanged
- 2026-11-17 b74: refined with SWE-Protege; statement unchanged
- 2026-11-17 b74: scored-finding-match-ladder (technique) attached from the AI commit debt study; statement unchanged
