---
name: "Deterministic first: code before model judgment"
aliases: [rule before LM, deterministic first]
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations: []
---
Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline; where both run, cheap code checks gate the paid model step.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM rule-based workflow induction (dedupe by action sequence) nearly tied LM induction on one benchmark
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning: plain embedding retrieval (0.630) beat LLM reranking (0.598) and LLM rewriting of memories (0.608)
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros commit gate runs version coherence, syntax and hermetic tests before any paid reviewer is called
- bound: notes/items/gh-saphan-ai-proven.md: a code rule can misjudge too; a word-matching refuter can refute a true finding (a heuristic, unmeasured)
- +29 more like these: notes/items/arxiv-org-abs-2501-12862.md (model judge only without ground truth); notes/items/arxiv-org-abs-2402-09171.md (code filters gate generated tests); notes/items/arxiv-org-abs-2511-21654.md (judge on flags only, unmeasured); notes/items/arxiv-org-abs-2604-01518.md (avoid); notes/items/anthropic-com-engineering-building-effective-agents.md (simplest system first); notes/items/earendil-com-posts-measuring-code-sloppiness.md (judges flipped under renaming); notes/items/code-claude-com-docs-en-remote-control.md (prompts push by rule); notes/items/testdesiderata-com.md (static rules for most properties); notes/items/arxiv-org-abs-2602-05465.md (no re-ask-unstable model gate); notes/items/gh-hamelsmu-evals-skills.md (code check over a judge); notes/items/gh-reviewdog-reviewdog.md (baseline an LLM must beat); notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md (deterministic work as scripts); notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md (model confirms a scriptable check; avoid); notes/items/arize-com-resources-agent-evals-from-traces.md (code where reviewers never disagree); notes/items/gh-langfuse-langfuse.md; notes/items/gh-metr-inspect-agents.md; notes/items/gh-cmpnd-ai-skilled-proposer.md (proposals must parse); notes/items/gh-se2p-pynguin.md (model steps around a search); notes/items/gh-anthropics-skills.md; notes/items/abseil-io-resources-swe-book-html-ch23-html.md; notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/arxiv-org-abs-2608-04828.md (62% judge-scored; avoid); notes/items/arxiv-org-abs-2610-07757.md (formatting rules to the formatter); notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md (lint and push as code nodes; code autofixes first, unmeasured); notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md; notes/items/gh-alibaba-open-code-review.md; notes/items/gh-github-gh-aw.md; notes/items/gh-qybaihe-mu.md (judge earns active by numbers); notes/items/gh-uber-piranha.md (agent calls a rewrite engine, unmeasured)
- +31 more like these: notes/items/arxiv-org-abs-2501-12862.md (model judge only without ground truth); notes/items/arxiv-org-abs-2402-09171.md (code filters gate generated tests); notes/items/arxiv-org-abs-2511-21654.md (judge on flags only, unmeasured); notes/items/arxiv-org-abs-2604-01518.md (avoid); notes/items/anthropic-com-engineering-building-effective-agents.md (simplest system first); notes/items/earendil-com-posts-measuring-code-sloppiness.md (judges flipped under renaming); notes/items/code-claude-com-docs-en-remote-control.md (prompts push by rule); notes/items/testdesiderata-com.md (static rules for most properties); notes/items/arxiv-org-abs-2602-05465.md (no re-ask-unstable model gate); notes/items/gh-hamelsmu-evals-skills.md (code check over a judge); notes/items/gh-reviewdog-reviewdog.md (baseline an LLM must beat); notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md (deterministic work as scripts); notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md (model confirms a scriptable check; avoid); notes/items/arize-com-resources-agent-evals-from-traces.md (code where reviewers never disagree); notes/items/gh-langfuse-langfuse.md; notes/items/gh-metr-inspect-agents.md; notes/items/gh-cmpnd-ai-skilled-proposer.md (proposals must parse); notes/items/gh-se2p-pynguin.md (model steps around a search); notes/items/gh-anthropics-skills.md; notes/items/abseil-io-resources-swe-book-html-ch23-html.md; notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/arxiv-org-abs-2608-04828.md (62% judge-scored; avoid); notes/items/arxiv-org-abs-2610-07757.md (formatting rules to the formatter); notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md (lint and push as code nodes; code autofixes first, unmeasured); notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md; notes/items/gh-alibaba-open-code-review.md; notes/items/gh-github-gh-aw.md; notes/items/gh-qybaihe-mu.md (judge earns active by numbers); notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md; notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md; notes/items/arxiv-org-abs-2601-00753.md
- +30 more like these: notes/items/arxiv-org-abs-2501-12862.md (model judge only without ground truth); notes/items/arxiv-org-abs-2402-09171.md (code filters gate generated tests); notes/items/arxiv-org-abs-2511-21654.md (judge on flags only, unmeasured); notes/items/arxiv-org-abs-2604-01518.md (avoid); notes/items/anthropic-com-engineering-building-effective-agents.md (simplest system first); notes/items/earendil-com-posts-measuring-code-sloppiness.md (judges flipped under renaming); notes/items/code-claude-com-docs-en-remote-control.md (prompts push by rule); notes/items/testdesiderata-com.md (static rules for most properties); notes/items/arxiv-org-abs-2602-05465.md (no re-ask-unstable model gate); notes/items/gh-hamelsmu-evals-skills.md (code check over a judge); notes/items/gh-reviewdog-reviewdog.md (baseline an LLM must beat); notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md (deterministic work as scripts); notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md (model confirms a scriptable check; avoid); notes/items/arize-com-resources-agent-evals-from-traces.md (code where reviewers never disagree); notes/items/gh-langfuse-langfuse.md; notes/items/gh-metr-inspect-agents.md; notes/items/gh-cmpnd-ai-skilled-proposer.md (proposals must parse); notes/items/gh-se2p-pynguin.md (model steps around a search); notes/items/gh-anthropics-skills.md; notes/items/abseil-io-resources-swe-book-html-ch23-html.md; notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/arxiv-org-abs-2608-04828.md (62% judge-scored; avoid); notes/items/arxiv-org-abs-2610-07757.md (formatting rules to the formatter); notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md (lint and push as code nodes; code autofixes first, unmeasured); notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md; notes/items/gh-alibaba-open-code-review.md; notes/items/gh-github-gh-aw.md; notes/items/gh-qybaihe-mu.md (judge earns active by numbers); notes/items/ona-com-stories-knip-automation.md (finder writes the cut list, unmeasured); notes/items/uber-com-us-en-blog-ai-code-cleanup.md

## History
- 2026-11-15 b1: created from AWM, partial overlap with deterministic-memory-validator
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; a second case where the added model step lost to the simpler one
- 2026-11-15 s1: widened from "order to try methods in" to "deterministic first" generally, so deterministic-memory-validator becomes its child; project content moved to consumption layer
- 2026-11-15 b3: refined with Ouroboros; statement adds ordering: code checks gate the model step
- 2026-11-16 s2: hub review v2 applied (signed off): hub wasted-model-calls
- 2026-11-16 b4: refined with evals-skills; statement unchanged
- 2026-11-16 b6: refined with Darwin Godel Machine; statement unchanged; validity-gate-before-scoring attached
- 2026-11-16 f6: DGM line removed; the same technique is the evidence item validity-gate-before-scoring (verifier b6: one outcome per item)
- 2026-11-16 b7: refined with Stripe's Minions posts; statement unchanged
- 2026-11-16 b10: refined with Test Desiderata; statement unchanged
- 2026-11-16 b10: refined with Anthropic's Agent Skills post; statement unchanged
- 2026-11-16 b10: bm25-beat-most-neural-zero-shot (evidence+) attached from BEIR; statement unchanged
- 2026-11-16 b11: refined with Measuring Code Sloppiness; statement unchanged
- 2026-11-16 b12: refined with the LLM flaky-test classification study; llm-flake-classification-near-chance attached; statement unchanged
- 2026-11-16 b12: refined with the Remote Control docs; statement unchanged
- 2026-11-16 b12: tell-agent-checks-run-automatically (technique) attached; statement unchanged
- 2026-11-16 b12: refined with Building effective agents; the earendil line folded into the counted tail; statement unchanged
- 2026-11-16 b13: survival-filter-beat-learned-critic (evidence+) attached; statement unchanged
- 2026-11-16 b13: agent-self-trim-weakest (evidence+) attached from TRIM; statement unchanged
- 2026-11-16 b13: checkable-conditions-only (technique) attached from ECLoop; statement unchanged
- 2026-11-16 f-b12: earendil and testdesiderata tail entries regain their '(unmeasured)' markers, the earendil reason (judges flipped under renaming) and the testdesiderata limit (rules can punish legitimate tests) (verifier b12: the b12 folds dropped them); statement unchanged
- 2026-11-16 b14: lenses-stand-down-for-scanners (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b14: trajectory-span-checks (technique) attached from Pydantic AI; statement unchanged
- 2026-11-16 b14: refined with reviewdog (counted line); evals-skills line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: agent-skills line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b15: refined with the SWE-agent review_on_submit_m study (counted line); statement unchanged
- 2026-11-16 b16: llm-mutants-realistic-but-less-valid (evidence+) attached from the LLM-versus-rule mutation study; statement unchanged
- 2026-11-16 b16: marker-strings-graded-by-grep (technique) attached from the program-repair agent trajectory study; statement unchanged
- 2026-11-16 b16: embedding-filter-beat-judge-add (evidence+) attached from ShinkaEvolve; statement unchanged
- 2026-11-16 f-b15: refined with Arize's agent evals from traces (counted line), moved from error-analysis-before-evaluators (verifier b15); testdesiderata gloss shortened for room; statement unchanged
- 2026-11-16 f-b15: earendil and reviewdog glosses shortened for room; statement unchanged
- 2026-11-16 b17: refined with EvilGenie (counted line); statement unchanged
- 2026-11-16 b18: expressibility-audit-before-spend and search-replace-blocks-code-builds-diff (technique) attached from the act-context study; statement unchanged
- 2026-11-16 b18: command-regex-then-model-confirm (technique) attached from SWE-Bench Pro Verified; statement unchanged
- 2026-11-16 b18: runtime-evidence-beat-transcript-detector (evidence+) attached from BenchShield; statement unchanged
- 2026-11-16 b18: offline-run-refuses-api-key (technique) attached from When Agent Evaluation Becomes Unreliable; statement unchanged
- 2026-11-16 b18: strong-model-writes-frozen-harness (technique) attached from System1-Arena; statement unchanged
- 2026-11-16 b20: mechanical-repeat-detection (technique) and judge-missed-identical-repeat (evidence+) attached from the token-waste paper; statement unchanged
- 2026-11-16 b20: Sources line on recorded-fixtures-not-model-calls from UNCUT; statement unchanged
- 2026-11-16 b21: leakage-denylist-before-critic (technique) attached from RRSI; statement unchanged
- 2026-11-16 b22: refined with Langfuse (counted line); statement unchanged
- 2026-11-16 b22: one counted-line gloss shortened for room, content kept; statement unchanged
- 2026-11-16 b22: refined with METR inspect-agents (counted line); statement unchanged
- 2026-11-16 b24: run-health-rates-beside-resolve (technique) attached from SWE-Gym; statement unchanged
- 2026-11-16 b25: refined with TestGen-LLM (counted line; two glosses shortened for room); generated-test-filter-chain (technique) and generated-test-funnel (evidence+) attached; statement unchanged
- 2026-11-16 b25: code-picks-sites-model-fills and parse-and-dedupe-model-mutants (technique), llm-survivors-one-fifth-equivalent and llm-mutants-reproduced-real-bugs (evidence+) attached from LLMorpheus; statement unchanged
- 2026-11-16 b25: refined with ACH (counted line; three glosses shortened for room); kill-gated-test-admission (technique) and ach-mutant-funnel (evidence+) attached; statement unchanged
- 2026-11-16 b26: refined with PROBE; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 16 lines counted
- 2026-11-16 b27: refined with skilled-proposer; statement unchanged
- 2026-11-16 b28: refined with Proven; statement unchanged
- 2026-11-16 b28: model-call-on-search-stall (technique) attached; statement unchanged
- 2026-11-16 b28: gate-model-test-rewrite-by-code (technique) attached; statement unchanged
- 2026-11-16 b28: refined with Pynguin (counted line); statement unchanged
- 2026-11-16 b30: facts-from-evidence-shapes (technique) attached from TokenEconomizer; statement unchanged
- 2026-11-16 f-b25: llm-mutants-reproduced-real-bugs changed from evidence+ to evidence- (verifier b25, log 3168): the model step did what rule operators cannot; statement unchanged
- 2026-11-16 f-b25: edit-format-raised-patch-apply (evidence+) attached from SWT-Bench, moved from answers-code-reads-go-through-typed-tools (verifier b25, log 3173); statement unchanged
- 2026-11-16 f-b26: verifier b26 (log 3327): records that b26 shortened the Stripe line; its clause on code autofixes for known CI failure types is present in the current line; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: refined with anthropics/skills (counted line: grader told to prefer scripts; one older gloss shortened for room, wording only); statement unchanged
- 2026-11-16 b31: grep-baseline-near-embedding-recall (evidence+) attached from Basic Memory; statement unchanged
- 2026-11-16 b31: embedding-gate-then-model-merge (technique) attached from the Agentic Context Engine repo; statement unchanged
- 2026-11-16 b32: refined with the Google SWE book ch. 22 (counted line); statement unchanged
- 2026-11-16 b32: refined with the Google SWE book ch. 23 (counted line); fast-presubmit-predicts-rest (evidence+) attached; statement unchanged
- 2026-11-16 b32: structured-output-rerun-equal-or-better (evidence+) and tolerant-verdict-line-parser (technique) attached from "Let Me Speak Freely?"; statement unchanged
- 2026-11-16 b32: exact-failing-run-sets-suffice (evidence+) attached from Systemic Flakiness; statement unchanged
- 2026-11-16 b32: flaky-build-detector-vs-baselines (evidence+) attached from Flaky Builds in GitHub Actions; statement unchanged
- 2026-11-16 b33: refined with SWE-Marathon (counted line); statement unchanged
- 2026-11-16 b33: bounded with SWE-Marathon's anti-cheat soundness check; Stripe line folded into the count for room; statement unchanged
- 2026-11-16 b33: refined with Skill-Use (counted line; one tail gloss shortened for room); statement unchanged
- 2026-11-16 b33: refined with RepoNorm (counted line, short gloss for room); style-prose-worse-than-tool attached; statement unchanged
- 2026-11-16 f-b28: saphan-ai/proven counted entry turned into a bound line (verifier b28, log 3653): a weak code heuristic limits code-first, it is not an instance of using judgment where code could do; statement unchanged
- 2026-11-16 f-b28: seven counted-entry glosses shortened for room (wording only); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with the Evil Martians agent-hooks post (counted line); statement unchanged
- 2026-11-16 b36: refined with the ocr repo (counted line); one-selection-function-for-preview-and-run (technique) attached; statement unchanged
- 2026-11-16 b36: fresh-check-ledger-before-judge (technique) attached from pi-warden; statement unchanged
- 2026-11-16 b36: refined with gh-aw (counted line; one older gloss shortened for room, wording only); statement unchanged
- 2026-11-16 b36: instruction-file-prefetch-checks (technique) attached from the AGENTS.md curator issue; statement unchanged
- 2026-11-16 b38: refined with mu (counted line); decision-point-off-shadow-active (technique) attached; statement unchanged
- 2026-11-16 f-b33: arxiv-org-abs-2606-07682 bound line removed (verifier b33, log 4359): the banned regex was replaced by structural code defenses, not a model judge, so it is a weak code check, not a case where code fails against a model; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: refined with the Piranha study (counted line); chain-rewrites-to-fixed-point and deterministic-fixers-before-agent-fixers (technique) attached; statement unchanged
- 2026-11-16 b41: refined with the Orca reviewer-gates post (two lines); llm-reviewer-rule-leaked (evidence+) attached; statement unchanged
- 2026-11-16 b40: refined with Ona's Knip automation post (counted line); statement unchanged
- 2026-11-16 b40: refined with Uber's AutoClean post (counted line, bare path for room: deterministic CI fixers first, agentic only for unknown failures); rule-tool-for-semantic-rewrites (technique) and rule-based-cleanup-diffs-landed (evidence+) attached; statement unchanged
- 2026-11-16 b40: keyword-baseline-over-half (evidence+) attached from Memory Tax; statement unchanged
- 2026-11-16 b40: entity-merge-without-model (technique) attached from the mem0 repo; statement unchanged
