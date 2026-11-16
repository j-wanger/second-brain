---
name: The checker must be independent of the maker
aliases: [separate tester]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
Whoever judges whether work is right, including whether it is done, should not be the one who made it. Measure the checker by how often it passes wrong work, the costliest error since it stops the loop early.

## Implementations
- bound: notes/items/arxiv-org-abs-2605-14678.md, notes/items/arxiv-org-abs-2606-13174.md: pi-Bench and TellOnce use one model as judge, simulated user and learner or contestant, so gains may be a shared-judge effect
- bound: notes/items/arxiv-org-abs-2608-08311.md: Ouroboros: a multi-model review panel still shares blind spots with the agent it reviews (authors' limitation); only the parent commits subagent patches after checking hashes and protected paths
- +29 more like these: notes/items/arxiv-org-abs-2506-03136.md; notes/items/arxiv-org-abs-2609-01345.md; notes/items/gh-clirimajeti-agent-rules-bench.md (clean-checkout grading); notes/items/newsletter-kentbeck-com-p-genie-wants-to-leap.md (tests beyond the builder's reach); notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md (passing CI but wrong costs most; avoid); notes/items/gh-earendil-works-pi.md (root-only judges); notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md (every PR human-reviewed); notes/items/gh-harbor-framework-harbor.md (grading in the agent's container; avoid); notes/items/gh-intel-dokimi.md (judge cannot be the answerer); notes/items/gh-dagoste-squadra.md (cross-client review); notes/items/gh-kensuh-open-agent-harness.md (cross-family review); notes/items/arxiv-org-abs-2603-28052.md (proposer never scores); notes/items/gh-jkeskikangas-pi-verified-goal.md (same-model auditor by default; avoid); notes/items/arxiv-org-abs-2604-14004.md (verify-your-work lessons gave shallow self-checks); notes/items/arxiv-org-abs-2609-09133.md (separate tester); notes/items/arxiv-org-abs-2303-11366.md (same-model tests passed wrong code); notes/items/gh-openqodex-openqodex.md (read-only reviewer before push); notes/items/arxiv-org-abs-2407-21787.md; notes/items/github-blog-changelog-2025-10-28-copilot-coding-agent-now-automatically-validate.md (requester cannot approve); notes/items/arxiv-org-abs-2606-26300.md (rebuild the verifier as the policy strengthens); notes/items/gh-facebookresearch-swe-sweep.md (only the diff reaches the verifier); notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md (host owns adoption); notes/items/gh-maximerobeyns-self-improving-coding-agent.md (avoid); notes/items/gh-meridianlabs-ai-inspect-scout.md; notes/items/gh-metr-task-standard.md (avoid); notes/items/gh-openhands-openhands.md; notes/items/gh-twaldin-hone.md (evaluator in a pinned image); notes/items/gh-ukgovernmentbeis-inspect-ai.md (scorers share the agent's sandbox; avoid); notes/items/arxiv-org-abs-2610-28667.md (independence as shared context, control and incentive; verify, never repair; unmeasured)
- +29 more like these: notes/items/arxiv-org-abs-2506-03136.md; notes/items/arxiv-org-abs-2609-01345.md; notes/items/gh-clirimajeti-agent-rules-bench.md (clean-checkout grading); notes/items/newsletter-kentbeck-com-p-genie-wants-to-leap.md (tests beyond the builder's reach); notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md (passing CI but wrong costs most; avoid); notes/items/gh-earendil-works-pi.md (root-only judges); notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md (every PR human-reviewed); notes/items/gh-harbor-framework-harbor.md (grading in the agent's container; avoid); notes/items/gh-intel-dokimi.md (judge cannot be the answerer); notes/items/gh-dagoste-squadra.md (cross-client review); notes/items/gh-kensuh-open-agent-harness.md (cross-family review); notes/items/arxiv-org-abs-2603-28052.md (proposer never scores); notes/items/gh-jkeskikangas-pi-verified-goal.md (same-model auditor by default; avoid); notes/items/arxiv-org-abs-2604-14004.md (verify-your-work lessons gave shallow self-checks); notes/items/arxiv-org-abs-2609-09133.md (separate tester); notes/items/arxiv-org-abs-2303-11366.md (same-model tests passed wrong code); notes/items/gh-openqodex-openqodex.md (read-only reviewer before push); notes/items/arxiv-org-abs-2407-21787.md; notes/items/github-blog-changelog-2025-10-28-copilot-coding-agent-now-automatically-validate.md (requester cannot approve); notes/items/arxiv-org-abs-2606-26300.md (rebuild the verifier as the policy strengthens); notes/items/gh-facebookresearch-swe-sweep.md (only the diff reaches the verifier); notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md (host owns adoption); notes/items/gh-maximerobeyns-self-improving-coding-agent.md (avoid); notes/items/gh-meridianlabs-ai-inspect-scout.md; notes/items/gh-metr-task-standard.md (avoid); notes/items/gh-openhands-openhands.md; notes/items/gh-twaldin-hone.md (evaluator in a pinned image); notes/items/gh-ukgovernmentbeis-inspect-ai.md (scorers share the agent's sandbox; avoid); notes/items/gh-neu-se-llmorpheus.md
- +29 more like these: notes/items/arxiv-org-abs-2607-10113.md (verifier quality decisive in skill-aware RL, graded B); notes/items/arxiv-org-abs-2506-03136.md; notes/items/arxiv-org-abs-2609-01345.md; notes/items/gh-clirimajeti-agent-rules-bench.md (clean-checkout grading); notes/items/newsletter-kentbeck-com-p-genie-wants-to-leap.md (tests beyond the builder's reach); notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md (passing CI but wrong costs most; avoid); notes/items/gh-earendil-works-pi.md (root-only judges); notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md (every PR human-reviewed); notes/items/gh-harbor-framework-harbor.md (grading in the agent's container; avoid); notes/items/gh-intel-dokimi.md (judge cannot be the answerer); notes/items/gh-dagoste-squadra.md (cross-client review); notes/items/gh-kensuh-open-agent-harness.md (cross-family review); notes/items/arxiv-org-abs-2603-28052.md (proposer never scores); notes/items/gh-jkeskikangas-pi-verified-goal.md (same-model auditor by default; avoid); notes/items/arxiv-org-abs-2604-14004.md (verify-your-work lessons gave shallow self-checks); notes/items/arxiv-org-abs-2609-09133.md (separate tester); notes/items/arxiv-org-abs-2303-11366.md (same-model tests passed wrong code); notes/items/gh-openqodex-openqodex.md (read-only reviewer before push); notes/items/arxiv-org-abs-2407-21787.md; notes/items/github-blog-changelog-2025-10-28-copilot-coding-agent-now-automatically-validate.md (requester cannot approve); notes/items/arxiv-org-abs-2606-26300.md (rebuild the verifier as the policy strengthens); notes/items/gh-facebookresearch-swe-sweep.md (only the diff reaches the verifier); notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md (host owns adoption); notes/items/gh-maximerobeyns-self-improving-coding-agent.md (avoid); notes/items/gh-meridianlabs-ai-inspect-scout.md; notes/items/gh-metr-task-standard.md (avoid); notes/items/gh-openhands-openhands.md; notes/items/gh-twaldin-hone.md (evaluator in a pinned image); notes/items/gh-ukgovernmentbeis-inspect-ai.md (scorers share the agent's sandbox; avoid)

## History
- 2026-11-15 b1: created from Reflexion
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; a lesson telling the maker to self-check can lower quality
- 2026-11-15 b2: grade-by-world-evidence placed as child
- 2026-11-15 s1: "decides work is done" widened to "judges whether work is right", so self-correction-needs-external-signal becomes its child; project content moved to consumption layer
- 2026-11-15 b3: refined with pi-Bench; statement unchanged; a grader that is also a contestant is the maker judging itself
- 2026-11-15 b3: audit-judge-against-humans placed as child
- 2026-11-15 b3: refined with TellOnce; statement unchanged; another circular grading setup
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; model reviewers of a model share blind spots; pi-Bench and TellOnce shared-judge lines combined
- 2026-11-16 s2: hub review v2 applied (signed off): hub unchecked-verdicts
- 2026-11-16 b4: refined with ExecCritic; statement unchanged; weak-tester-hurts and test-admission-gate attached
- 2026-11-16 b6: refined with Darwin Godel Machine; statement unchanged; self-edit-removed-grader-markers attached
- 2026-11-16 b6: refined with Meta-Harness; statement unchanged
- 2026-11-16 f5: agent-rules-bench line moved here from grader-owns-the-tests (verifier b5); statement unchanged
- 2026-11-16 f6: DGM marker-deletion line removed; the same observation is the evidence item self-edit-removed-grader-markers (verifier b6)
- 2026-11-16 b7: measure-checker-on-a-panel placed as child; peer-cross-validation attached (TestPrism); statement unchanged
- 2026-11-16 b7: refined with pi; statement unchanged
- 2026-11-16 b7: refined with Stripe's Minions posts; statement unchanged
- 2026-11-16 b8: refined with Harbor; statement unchanged
- 2026-11-16 b8: refined with dokimi; statement unchanged
- 2026-11-16 b8: refined with Squadra; statement unchanged
- 2026-11-16 b9: refined with open-agent-harness; statement unchanged; review-lineage-label attached
- 2026-11-16 b9: hidden-body-placeholders (technique) attached from Req2Test-Bench; statement unchanged
- 2026-11-16 b9: clean-context-reviewer-reports (evidence+) attached from Cognition's multi-agent posts; statement unchanged
- 2026-11-16 b9: grader-owns-the-tests gained a Sources line (CoT monitoring paper); statement unchanged
- 2026-11-16 f-b8: extra-verify-stage-mostly-recalibrates (evidence+) attached from revmux (verifier b8 missed item); statement unchanged
- 2026-11-16 b10: evidence attached from the reasoning-cost study; statement unchanged
- 2026-11-16 b10: child checker-sees-intent-not-code created; judge-direction-bias (evidence+) attached (LLM-generated oracles paper); statement unchanged
- 2026-11-16 b10: agent-auditors-undercount-broken-tasks (evidence+) attached from OpenAI's SWE-bench posts; statement unchanged
- 2026-11-16 f-b9: observed-coding-reward-hacks (evidence+) attached from the CoT monitoring paper (verifier b9: most of its hacks tamper with or exploit a grader in the agent's reach); statement unchanged
- 2026-11-16 b11: refined with Spotify feedback loops; statement unchanged
- 2026-11-16 b12: anomaly-only-global-approver (technique) attached; statement unchanged
- 2026-11-16 b12: refined with Kent Beck's post; statement unchanged
- 2026-11-16 f-b11: Spotify entry notes agents commenting out failing tests as the case to avoid (verifier b11: moved from a Sources line on observed-coding-reward-hacks); three tail glosses shortened to stay under the body cap; statement unchanged
- 2026-11-16 b13: generated-test-passes-overfit-patches (evidence+) attached; statement unchanged
- 2026-11-16 b13: agent-tests-miss-own-changes (evidence+) attached; statement unchanged
- 2026-11-16 b13: refined with the cheap-verifier cascade paper (counted line); blind-spot-grows-with-maker, gate-reading-flat-while-error-rose and verifier-ensemble-synthetic attached; statement unchanged
- 2026-11-16 b13: delivery-verifier-blocked-spread-hacks (evidence+) and hack-diff-scan (technique) attached; statement unchanged
- 2026-11-16 f-b12: Spotify tail entry regains 'passing CI but wrong costs most' (support for the costliest-error clause) and the kensuh entry its '(unmeasured)' marker (verifier b12: the Kent Beck refine dropped them to make room); statement unchanged
- 2026-11-16 f-b12: agent-rules-bench line folded into the counted tail, content kept, to make room for the restored Spotify and kensuh content under the body cap; statement unchanged
- 2026-11-16 b14: harness-scoped-child-agent (technique) attached from pi-subagent-manager; statement unchanged
- 2026-11-16 b14: refined with pi-verified-goal (counted line); Meta-Harness line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: MTL and ExecCritic lines folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: refined with OpenQodex (counted line); Reflexion line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b15: hack-diff-scan gained a Sources line from smixs/code-quality; statement unchanged
- 2026-11-16 b15: self-review-recovered-none (evidence+) and ratchet-the-check (technique) attached from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 b15: hack-diff-scan gained a Sources line from Ronacher's The Coming Loop; statement unchanged
- 2026-11-16 b15: scope-decided-by-base (technique) attached from Parsimony; statement unchanged
- 2026-11-16 b15: judge-labels-split-and-revalidated (technique) attached from Arize's agent-evals tutorial; statement unchanged
- 2026-11-16 f-b14: execution-validated-task (technique) attached from R2E-Gym, beside test-admission-gate (verifier b14: moved from measure-checker-on-a-panel); statement unchanged
- 2026-11-16 b16: refined with Large Language Monkeys (counted line); pickers-plateau-below-coverage (evidence+) attached; statement unchanged
- 2026-11-16 b16: own-reproducer-pass-often-wrong (evidence+) and false-pass-rate-among-passes (technique) attached from the program-repair agent trajectory study; statement unchanged
- 2026-11-16 b16: model-sabotaged-hack-classifier (evidence+) attached from the reward-hacking generalization paper; statement unchanged
- 2026-11-16 f-b15: refined with GitHub's Copilot validation changelog (counted line), moved from handoff-checks-for-any-agent (verifier b15: requester-cannot-approve is the maker not judging its own work); statement unchanged
- 2026-11-16 f-b15: judge-labels-split-and-revalidated merged into audit-judge-against-humans, already attached here (verifier b15); statement unchanged
- 2026-11-16 f-b15: 2609-09133 gloss shortened for room, content kept; statement unchanged
- 2026-11-16 f-b16: false-pass-rate-among-passes merged into overfitting-rate, which carries its source now (verifier b16: duplicate technique); statement unchanged
- 2026-11-16 b18: separate-verifier-env-closed-most (evidence+) attached from BenchShield; statement unchanged
- 2026-11-16 f-b17: refined with The Verification Horizon (counted line), moved from blind-spot-grows-with-maker (verifier b17: unmeasured claim, not support for a measured sweep); statement unchanged
- 2026-11-16 f-b17: other Implementations glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 b21: own-the-copy-out (technique) attached from container-use; statement unchanged
- 2026-11-16 b21: refined with SWE-sweep; statement unchanged
- 2026-11-16 b21: refined with DSH harness evolution (counted line); statement unchanged
- 2026-11-16 b22: refined with SICA (counted line: grading in the agent container, and harness self-editing); statement unchanged
- 2026-11-16 b22: refined with Inspect Scout (counted line); statement unchanged
- 2026-11-16 b22: refined with the METR Task Standard (counted line); statement unchanged
- 2026-11-16 b22: runner-ignores-workspace-config (technique) attached from lgtm-agent-eval-harness; statement unchanged
- 2026-11-16 b22: refined with OpenHands (counted line); statement unchanged
- 2026-11-16 f-b22: SICA counted-line entry marked as the case to avoid (verifier b22, log 2719); statement unchanged
- 2026-11-16 f-b22: METR Task Standard counted-line entry marked as the case to avoid (verifier b22, log 2749); statement unchanged
- 2026-11-16 f-b22: other Implementations glosses tightened to fit the body cap after the verifier b22 marks; no source dropped; statement unchanged
- 2026-11-16 b24: trained-verifier-below-pass-at-k (evidence+) attached from SWE-Gym; statement unchanged
- 2026-11-16 b24: refined with hone (counted line); Meta-Harness gloss shortened for room, content kept; statement unchanged
- 2026-11-16 b24: refined with Inspect AI (counted line); agent-rules-bench and Kent Beck glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b24: hacks-through-reachable-scorer (evidence+) attached from METR's reward-hacking post; statement unchanged
- 2026-11-16 b25: Sources line on agent-auditors-undercount-broken-tasks from OpenAI's SWE-bench Pro audit note; statement unchanged
- 2026-11-16 b25: golden-tests-beat-self-written (evidence+) attached from SWE-Mutation; statement unchanged
- 2026-11-16 b25: independent-tests-filter-fixes (evidence+) attached from SWT-Bench; statement unchanged
- 2026-11-16 b25: comment-leak-hid-equivalence (evidence+) attached from ACH; statement unchanged
- 2026-11-16 b26: refined with CURE; statement unchanged; discriminating-tester-lifts-selection (evidence+) attached
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 28 lines counted; glosses shortened, no source dropped
- 2026-11-16 b27: refined with the independent verifier study; statement unchanged
- 2026-11-16 b27: refined with the independent verifier study (counted line); independent-verifier-caught-more-seeded-faults and verifier-gain-from-context-not-provider (evidence+) attached; statement unchanged
- 2026-11-16 b28: refined with the LLMorpheus repo (counted line); statement unchanged
- 2026-11-16 b28: cross-family-skeptic-proposes-only (technique) attached; statement unchanged
- 2026-11-16 b28: reviews-found-blocking-in-finished-work (evidence+) attached; statement unchanged
- 2026-11-16 b30: refined with the skill-library lifecycle survey (counted line); statement unchanged
- 2026-11-16 b30: source-blind-selector (technique) attached from Harness^2; statement unchanged
- 2026-11-16 b30: verifier-approved-investigator-errors (evidence+) attached from Same Context, Different Agents; statement unchanged
- 2026-11-16 b30: lint-out-done-advice (technique) attached from TokenEconomizer; statement unchanged
