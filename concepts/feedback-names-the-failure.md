---
name: "Feedback names what failed, not just a score"
aliases: [diagnostic feedback, failing case plus reason]
kind: principle
parent: self-correction-needs-external-signal
hubs:
  - {hub: repeated-mistakes, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: verbal-reflection-on-failure, type: supports, why: a named failure gives the reflection something concrete to diagnose}
---
The outside check should return the failing case and why it failed, not only a pass rate. The agent acts more directly on a named error than on a number.

## Implementations
- notes/items/arxiv-org-abs-2602-16173.md: PAHF shopping uses a deterministic rule checker that names the single wrong attribute after each action
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce returns the failed rule at delivery for a capped repair; repair alone gave 2.1-5.2 points
- notes/items/arxiv-org-abs-2507-19457.md: GEPA's metric returns text with each score (compiler errors, failed constraints, which hop missed the evidence) as the main input to reflection
- notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md: an open-source harness resets the conversation to the kickoff message when its turn-end checks fail, apparently discarding the failure text (the case to avoid; inferred from code)
- notes/items/gh-gepa-ai-gepa.md: GEPA's reflection model gets each example's inputs, outputs and feedback, betting that full traces teach more per rollout than a scalar reward (unmeasured)
- notes/items/arxiv-org-abs-2601-13295.md: send feedback between agents as a checkable artifact (failing test name, command, output), not prose, since unverifiable claims and broken commitments hurt coordination (unmeasured)
- notes/items/nodejs-org-api-child-process-html-spawning-bat-and-cmd-files-on-windows.md: a failure report names the spawn error code; a bare "exited 1" hid the cause (unmeasured)
- notes/items/arxiv-org-abs-2402-09171.md: errors fed forward, inferred
- +12 more like these: notes/items/arxiv-org-abs-2607-03523.md; notes/items/gh-anthropics-sandbox-runtime.md (deny reasons); notes/items/gh-carlrannaberg-claudekit.md (stop checks print the fix); notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md (resume carries check output, inferred); notes/items/gh-algorithmicsuperintelligence-openevolve.md (evaluator stderr, unmeasured); notes/items/gh-infini-ai-lab-hermit.md (full judge return); notes/items/arxiv-org-abs-2410-10762.md (unmeasured); notes/items/aider-chat-docs-usage-lint-test-html.md (lint and test output resent, within 3 reflections); notes/items/blog-aspect-build-bazel-can-write-to-the-source-folder.md (names file and fixing command); notes/items/factory-ai-using-linters-to-direct-agents.md (lint messages name the fix); notes/items/gh-factory-ai-eslint-plugin.md (message never links its rationale; avoid); notes/items/arxiv-org-abs-2304-00385.md (each patch's compile and test result is appended to the conversation instead of resampling many patches from one fixed prompt)
- notes/items/arxiv-org-abs-2610-10263.md: a resumed sub-agent should carry the failing check output and a narrowed next step, not the same brief (inferred, unmeasured)
- +2 more from lanes b39-b42 (listed without their own line): notes/items/arxiv-org-abs-2310-06298.md (informative failure output, unmeasured); notes/items/arxiv-org-abs-2503-18666.md (re-plan sent with an empty critique; avoid)
- notes/items/research-google-pubs-de-flake-your-tests-automatically-locating-root-causes-of-f.md: developers found a ranked list of suspicious lines confusing, so the tool reports one first divergence point instead (anecdote, no numbers)
- notes/items/research-google-pubs-de-flake-your-tests-automatically-locating-root-causes-of-f.md: developers asked for the flake type in words, such as 'RPC timing out'
- notes/items/arxiv-org-abs-2308-16557.md: MuTAP steers a test-writing model with the surviving mutant itself, a concrete executable signal, rather than general critique
- notes/items/uber-com-blog-flaky-tests-overhaul.md: the stated lesson that flake tickets containing the right information reversed the growth of unstable tests (unmeasured)
- notes/items/arxiv-org-abs-2602-08146.md: AdverTest feeds the tester each surviving mutant (code X mutated to Y went undetected) instead of coverage, since coverage says a line ran, not that its result was checked
- notes/items/arxiv-org-abs-2610-11464.md: a detector names the failure class (spec_mismatch) where hidden tests say only AssertionError; the authors credit the name with turning failures into usable skill lessons (unmeasured)

## History
- 2026-11-15 b2: created from PAHF, partial overlap with self-correction-needs-external-signal
- 2026-11-15 s1: overlaps turned into parent (it specifies the content of the external signal); project content moved to consumption layer
- 2026-11-15 b3: refined with TellOnce; statement unchanged
- 2026-11-16 s2: hub review v2 applied (signed off): hub repeated-mistakes, also unchecked-verdicts; statement replaced by the agreed text
- 2026-11-16 b6: refined with GEPA; statement unchanged; reflection-beats-rl-rollouts attached to verbal-reflection-on-failure
- 2026-11-16 b7: named-clause-feedback-lifts-compliance attached (RepoComplianceBench); statement unchanged
- 2026-11-16 b7: refined with Stripe's Minions posts; statement unchanged
- 2026-11-16 b8: refined with GEPA; statement unchanged
- 2026-11-16 b11: check-wording-caused-complaints attached; statement unchanged
- 2026-11-16 b11: trim-check-output-to-errors (technique) attached; statement unchanged
- 2026-11-16 f-b10: refined with the Node batch-file spawning note (verifier b10 missed item); statement unchanged
- 2026-11-16 b12: flake-record-keeps-messages (technique) attached; statement unchanged
- 2026-11-16 b12: refined with aider's lint and test loop; retry-with-test-output-gain attached; statement unchanged
- 2026-11-16 b13: refined with CooperBench; statement unchanged
- 2026-11-16 b13: uncovered-lines-feedback (technique) attached; statement unchanged
- 2026-11-16 b13: gate-beat-guidance-and-prose (evidence+) and unmet-list-every-step (technique) attached from ECLoop; statement unchanged
- 2026-11-16 b13: feedback-rounds-spread-hacks (evidence-) attached; statement unchanged
- 2026-11-16 b14: refined with claudekit; statement unchanged
- 2026-11-16 b14: test-feedback-raised-pass-at-high-cost (evidence+) attached from Commit0; statement unchanged
- 2026-11-16 b14: lint-feedback-hurt-open-models (evidence-) attached from Commit0: named lint errors still hurt some models; statement unchanged
- 2026-11-16 b14: bounded-correction-rounds (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b14: ci-failure-digest (technique) attached from Agent Orchestrator; statement unchanged
- 2026-11-16 b14: structured-validation-feedback (technique) attached from Pydantic AI; statement unchanged
- 2026-11-16 b15: refined with tintinweb/pi-subagents (counted line); statement unchanged
- 2026-11-16 b15: naming-the-question-moved-retries (evidence+), retry-leak-gate (technique) and freezing-stages-beat-final-check (evidence-) attached from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 b15: refined with Ronacher's The Coming Loop (counted line); statement unchanged
- 2026-11-16 f-b15: tintinweb/pi-subagents removed from the counted line and moved to enforce-advice-at-action-points (verifier b15: the source shows a delivery channel and timing, not feedback naming the failing case, and steering gate output into a running child is the note's proposal); statement unchanged
- 2026-11-16 b18: computed-diagnostics-to-proposer (technique) attached from Self-HPO; statement unchanged
- 2026-11-16 b20: refined with OpenEvolve; statement unchanged
- 2026-11-16 b20: refined with sandbox-runtime; statement unchanged
- 2026-11-16 b21: refined with Hermit (counted line); statement unchanged
- 2026-11-16 b23: metric-returns-feedback (technique) attached from DSPy; statement unchanged
- 2026-11-16 b25: refined with TestGen-LLM's qodo-cover reimplementation (counted line; two glosses shortened for room); statement unchanged
- 2026-11-16 b26: refined with Anchored Self-Play; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 7 lines counted
- 2026-11-16 b27: counterexample-feedback-not-test-code (technique) attached from the independent verifier study; statement unchanged
- 2026-11-16 b27: escape-feedback-without-the-diff (technique) attached from SessionFarmer; statement unchanged
- 2026-11-16 b28: agent-closes-one-mutant-gap (technique) attached; statement unchanged
- 2026-11-16 b28: refined with mutator (counted line); statement unchanged
- 2026-11-16 b29: refined with AFlow (counted line); statement unchanged
- 2026-11-16 f-b26: verifier b26 (log 3365): records that b26 reworded the claudekit counted-line gloss (wording only); statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b32: verifier-logs-raised-skill-gain (evidence+) attached from Letta's skill-learning post; statement unchanged
- 2026-11-16 b32: log-links-cut-debugging (evidence+) attached from the Google SWE book ch. 23; statement unchanged
- 2026-11-16 b32: model-shaped-test-output (technique) attached from the C compiler post; statement unchanged
- 2026-11-16 b34: Implementations line from the Bazel source-folder post (counted in the overflow); statement unchanged
- 2026-11-16 f-b28: mizchi/mutator counted entry removed (verifier b28, log 3624): the same item is already the technique agent-closes-one-mutant-gap; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with Factory's linters post (counted line); statement unchanged
- 2026-11-16 b36: block-reason-names-the-way-out (technique) attached from pi-warden; statement unchanged
- 2026-11-16 b36: refined with Factory's lint plugin (counted line; one older gloss shortened for room, wording only); lint-message-names-the-fix and rule-id-in-check-message (technique) attached; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b41: refined with the SAP HANA flaky-symptom paper; statement unchanged
- 2026-11-16 b41: refined with AgentSpec; statement unchanged
- 2026-11-16 b42: refined with SWE-chat (counted line); statement unchanged
- 2026-11-16 f-m-b35: nodejs child-process entry unfolded back to its full line with the bare exited 1 contrast (verifier m-b35, log 5376); 2402-09171 entry written out as a full line with its gloss unchanged so the counted line sits past the first 8; count +13 to +11; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 3 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: refined with the dynamic-concurrency study; same-brief-relaunch-repeated-failure attached; statement unchanged
- 2026-11-16 b44: hook-messages-never-reached-model (evidence+) attached from the hookify plugin; statement unchanged
- 2026-11-16 f-b41: arxiv-org-abs-2503-18666 entry marked the case to avoid (verifier b41, log 5645); statement unchanged
- 2026-11-16 f-b42: 2604-20779 entry removed (verifier b42, log 5878): a tester agent standing in for the inspecting human is independent-verifier; that idea is at its 250-word cap, so the entry is held only in the log; statement unchanged
- 2026-11-16 b48: refined with Google's Flakiness Debugger paper; statement unchanged
- 2026-11-16 b48: refined with Google's Flakiness Debugger paper (flake type in words); statement unchanged
- 2026-11-16 b49: Implementations line, repair-feedback-loop-more-fixes, repair-feedback-format-ablation, dynamic-repair-feedback and one-failing-test-in-prompt from ChatRepair; statement unchanged
- 2026-11-16 b51: regression-feedback-after-first-edit (technique) attached from TDAD; statement unchanged
- 2026-11-16 b51: intent-tester-raised-skill-pass, bare-fail-bit-made-wrong-assertions (evidence+) and locked-tests-with-diagnosis (technique) attached from CoEvoSkills; statement unchanged
- 2026-11-16 b52: named-requirement-still-violated (evidence-) attached from AgentSWE; statement unchanged
- 2026-11-16 b52: evidence attached from Gungnir; statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
- 2026-11-16 b52: evidence attached from BOBA; statement unchanged
- 2026-11-16 b54: diff-scoped-mutation-loop (technique) attached from Test Double's mutation-testing post; statement unchanged
- 2026-11-16 b54: retry-with-error-fixed-tests (evidence+) attached from TestPilot; statement unchanged
- 2026-11-16 b54: refined with MuTAP; survivor-feedback-raised-kill-rate (evidence+) and one-survivor-per-prompt (technique) attached; statement unchanged
- 2026-11-16 f-b48: refined with Uber's flaky-test overhaul (stated lesson, unmeasured), replacing the dropped finding informative-flake-tickets-reversed-growth (verifier b48, log 7201); statement unchanged
- 2026-11-16 b55: refined, Implementations line from AdverTest
- 2026-11-16 b56: refined with the evolved-grader paper; statement unchanged
