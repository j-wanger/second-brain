---
name: "Keep unintended answers and future information out of what is scored"
aliases: ["no answer leakage into memory", "learning sequences reported as such", "no leakage into context"]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "benchmark-contamination", type: "overlaps", why: "shared: test answers reaching the model can inflate the score or give unintended assistance, though exposure alone is not proven impact; differs: there through training data, here through learned memory or context helpers"}
  - {to: "score-decisions-as-made", type: "overlaps", why: "shared: later information must not be passed off as available to the agent; differs: here it leaks into the agent's context, there into grading past decisions, where later outcome evidence can still establish what happened"}
  - {to: induce-routines-from-successes, type: supports, why: bounds where lessons may be learned}
  - {to: precompute-before-the-question, type: supports, why: bounds what the offline pass may see}
---
Keep unintended answers and future information out of scored decisions through memory, helpers, simulated users, tools or feedback. A simulated user may know more than the agent if its help fits the role; report learning sequences as sequences.

## Implementations
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet learns online over the test set in order (the case to avoid)
- notes/items/arxiv-org-abs-2409-07429.md: AWM online induction mixes training and evaluation (the case to avoid)
- notes/items/arxiv-org-abs-2504-13171.md: sleep-time compute prepares context in an offline pass steered by example questions; whatever that pass sees can leak into answers, so its examples must come from training items only
- notes/items/arxiv-org-abs-2603-23231.md: PERMA's simulated user sees the gold preferences while correcting the agent, so its corrections can leak the answer (the case to avoid)
- notes/items/danluu-com-agentic-testing.md: Dan Luu's setup: a health-check helper agent sometimes leaked held-out tests mid-eval (the case to avoid)
- notes/items/arxiv-org-abs-2603-28052.md: Meta-Harness searches harnesses on the same 89 tasks it reports, with manual and regex leakage audits (the case to avoid)
- +13 more like these: notes/items/arxiv-org-abs-2608-07645.md; notes/items/arxiv-org-abs-2603-02766.md (avoid); notes/items/arxiv-org-abs-2603-00520.md (inferred); notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md (leftover pytest cache named hidden tests, avoid); notes/items/arxiv-org-abs-2607-26819.md (workspace rebuilt so the fix cannot leak); notes/items/gh-gepa-ai-gepa.md (reflection invites domain facts into evolved text, inferred); notes/items/gh-stryker-mutator-mutation-testing-elements.md (mutation report kept out of agent-visible files); notes/items/arxiv-org-abs-2608-08311.md (prompt forbids benchmark lookup; trajectories audited); notes/items/gh-msr-orchard-execcritic.md (tests frozen without gold labels); notes/items/gh-r2e-gym-r2e-gym.md (issue writer sees fix and hidden tests, avoid); notes/items/arxiv-org-abs-2407-21787.md (unmeasured); notes/items/gh-infini-ai-lab-hermit.md (streaming on test questions, avoid); notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md
- notes/items/arxiv-org-abs-2604-01687.md: CoEvoSkills feeds the hidden oracle's pass/fail bit into skill evolution and stops at reward 1.0 on the verifier that then scores it (the case to avoid, inferred from the README)
- notes/items/gh-google-research-reasoning-bank.md: lessons mined from evaluation or promotion splits would contaminate scoring, so extraction reads the training split only (unmeasured)
- notes/items/liao-gg-blog-agents-dont-need-memory.md: if agents write docs during scored runs, later runs read earlier runs' output; the note keeps doc writing outside the scored loop (inferred)
- notes/items/arxiv-org-abs-2602-08146.md: AdverTest's mutator sometimes plants mutants on lines that exist only in the fixed version, which leaks a hint (the case to avoid)
- notes/items/gh-yzhao062-agentpile.md: public agent-trace datasets such as TRAIL hold gold answers and patches, so showing them to an agent under test would leak test information (unmeasured)
- notes/items/docs-claude-com-en-docs-agents-and-tools-tool-use-memory-tool.md: memory that persists between independently scored runs carries hidden-test hints from one to the next; give each scored run a fresh empty store (unmeasured)
- sources/repos/AgentToolkit__toolguard.md: ToolGuard's design refuses to feed a generator metadata generated from the ground-truth run of the benchmark it is scored on (unmeasured)
- sources/repos/ace-agent__ace.md: ACE offline mode keeps the playbook with best validation accuracy (unmeasured)
- sources/repos/ace-agent__ace.md: ACE online mode tests each test window with the current playbook, then trains the playbook on that window, so later windows are scored with memory learned from earlier test windows (the case to avoid, unmeasured)
- sources/repos/benchflow-ai__skillsbench.md: task review rejects skills holding task-unique paths, oracle parameters, answer keys or logic mirroring the tests; prompts never name the skills (unmeasured)
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/swe_bench_pro/METHODOLOGY.md; a failure traced to not seeing the gold tests calls for reasoning from the task contract, not for showing the tests: ask whether a change improves the agent or hands it the oracle (unmeasured)
- sources/repos/thomasjoshi__agents-never-forget.md: memory of past attempts grows along each per-repository task sequence, and retrieval over-fetches 5x, keeps only same-sequence hits, dedupes by task id and fills an 8000-token budget; no gold-patch exclusion is stated (unmeasured)

## History
- 2026-11-15 b1: created from Dynamic Cheatsheet, with AWM as a second instance
- 2026-11-15 b1: refined with sleep-time compute; widened from "when memory is learned" to "what any context-preparing helper may see", since both are the same leak of test data into context
- 2026-11-15 b2: refined with PERMA; statement unchanged; a feedback simulator is another helper that must not see more than the agent may
- 2026-11-15 s1: sleep-time implementation line restated for any system; project content moved to consumption layer
- 2026-11-15 b3: overlap added to score-decisions-as-made (PerMemBench)
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; the agent itself must not fetch test answers
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores; statement replaced by the agreed text
- 2026-11-16 b4: refined with Dan Luu's agentic testing post; statement unchanged; a helper that saw held-out tests
- 2026-11-16 f4: Dan Luu line was tagged bound; it is an instance of the leak the idea forbids (verifier b4); tag removed
- 2026-11-16 b6: refined with Meta-Harness; statement unchanged; searching on the reported set is learning from test labels
- 2026-11-16 b6: refined with the textbook-baselines study; statement unchanged
- 2026-11-16 f6: leak line now names the DGM harness (verifier b6); statement unchanged
- 2026-11-16 b7: refined with RepoComplianceBench; statement unchanged
- 2026-11-16 b7: workspace-clean-of-grader-artifacts attached (textbook-baselines preprint); statement unchanged
- 2026-11-16 b8: refined with GEPA; statement unchanged
- 2026-11-16 b9: oracle-best-of-n-inflates (evidence+) attached from Req2Test-Bench; statement unchanged
- 2026-11-16 b9: swe-bench-passes-leak-or-weak, filtered-resolution-halves (evidence+), post-cutoff-and-leak-filter and ngram-overlap-leak-check (technique) attached from SWE-Bench+; statement unchanged
- 2026-11-16 b9: models-reproduce-gold-patches (evidence+) and contamination-auditor-agent (technique) attached from the SWE-bench Verified retirement writeup; statement unchanged
- 2026-11-16 b9: steer-on-visible-score-on-hidden (technique) attached from AI Agents That Matter; statement unchanged
- 2026-11-16 b9: observed-coding-reward-hacks (evidence+) attached from the CoT monitoring paper; statement unchanged
- 2026-11-16 b10: child bound-eval-sandbox-by-information created (eval-sandbox post); statement unchanged
- 2026-11-16 b10: benchmark-canary-and-gated-posting (technique) attached from OpenAI's SWE-bench post; statement unchanged
- 2026-11-16 f-b9: models-reproduce-gold-patches and contamination-auditor-agent moved to the new idea benchmark-contamination, overlaps relation added (verifier b9: pretraining contamination is not a leak through learned memory or helpers); statement unchanged
- 2026-11-16 f-b10: refined with the mutation-testing-elements note (verifier b10 missed item); statement unchanged
- 2026-11-16 b13: refined with SWE-ABS (counted line); statement unchanged
- 2026-11-16 b14: refined with the ExecCritic repo (counted line); Ouroboros line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: task-statement-without-test-info (technique) attached from R2E-Gym; statement unchanged
- 2026-11-16 f-b14: task-statement-without-test-info dropped as a technique and recorded as a counted case-to-avoid entry (verifier b14: the helper sees the fix and tests and is restrained only by prompt text); statement unchanged
- 2026-11-16 f-b14: five counted-tail glosses shortened to stay under the body cap after the R2E-Gym entry was added; content kept; statement unchanged
- 2026-11-16 b16: refined with Large Language Monkeys (counted line); statement unchanged
- 2026-11-16 b16: scaffold-leaked-benchmark-examples (evidence+) attached from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 f-b18: memory-scoped-per-repo-and-cut (technique) attached from VibeMemBench (verifier b18 missed item); statement unchanged
- 2026-11-16 b21: refined with Hermit (counted line); statement unchanged
- 2026-11-16 b22: refined with lgtm-agent-eval-harness (counted line); statement unchanged
- 2026-11-16 b23: reflect-on-train-select-on-val (technique) attached from DSPy; statement unchanged
- 2026-11-16 f-b22: lgtm-agent-eval-harness entry moved to bound-eval-sandbox-by-information, marked avoid (verifier b22, log 2770); statement unchanged
- 2026-11-16 b24: optimizer-sees-aggregates-only (technique) attached from SkillHone; statement unchanged
- 2026-11-16 b24: outcomes-are-hindsight-for-proposer (technique) attached from JevHarness; statement unchanged
- 2026-11-16 b26: refined with EvoSkill; statement unchanged
- 2026-11-16 b26: refined with the Mendel Godel Machine; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 13 lines counted
- 2026-11-16 b27: statement-cites-events-not-fix (technique) attached from SessionFarmer; statement unchanged
- 2026-11-16 b30: grader-verdict-tripwire (technique) attached from Harness^2; statement unchanged
- 2026-11-16 b30: few-memory-cards-did-most-harm (evidence+) attached from MemUse; statement unchanged
- 2026-11-16 b51: refined with CoEvoSkills; statement unchanged
- 2026-11-16 b60: refined with the ReasoningBank repo study; statement unchanged
- 2026-11-16 b61: refined with Liao's agent-memory post; statement unchanged
- 2026-11-16 f-b55: refined with AdverTest's mutant-placement leak (verifier b55, missed item at log 8469); statement unchanged
- 2026-11-17 b69: refined with agentpile; statement unchanged
- 2026-11-17 b74: refined with the Claude memory tool docs; statement unchanged
- 2026-11-17 f-b74: verifier b74 (log 11307): memory tool line phrased generally; the cell and sign-test framing moved to the project applies file
- 2026-11-17 b81: router-ood-gain-from-grader-cascade (evidence+) attached from the Agent-as-a-Router paper; statement unchanged
- 2026-11-17 b86: refined with the ToolGuard repo note; statement unchanged
- 2026-11-17 b95: train-only-experience-distiller (technique) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-17 b110: refined with the ACE repo study; statement unchanged
- 2026-11-17 f-b110: ACE line split (verifier b110, log 15612): online mode learns from gold labels of test windows that later windows are scored with, marked the case to avoid; offline best-validation selection kept as the instance; statement unchanged
- 2026-11-17 b116: refined from the SkillsBench repo note; statement unchanged
- 2026-11-18 b141: fresh-subagent-for-heldout-answers (technique) attached from the SkillOpt repo study; statement unchanged
- 2026-11-18 b151: Implementations line from the Ouroboros repo study; statement unchanged
- 2026-11-18 b155: simulated-user-reveals-stepwise (technique) attached from the tau-bench repo study; statement unchanged
- 2026-11-18 b155: whitelist-feedback-projection (technique) attached from the RSIHub repo study; statement unchanged
- 2026-11-18 f-b158: repair-hint-from-own-findings-only (technique) also attached (verifier b158, log 20958); statement unchanged
- 2026-11-18 f-b159: refined with the agents-never-forget repo study (verifier b159, log 21210): moved from the technique memory-scoped-per-repo-and-cut, whose fresh-instance, time-cut and gold-patch rules the source does not state; statement unchanged
- 2026-11-18 c: bound-eval-sandbox-by-information demoted to technique bound-eval-sandbox-by-information, attached here ('Applied to the eval environment: ... enforce that at one boundary' is how to carry out 'any helper... must see no more than the agent may... Otherwise test information leaks in'; the parent decides what the agent may see.)
- 2026-11-27 evaluation closeout: relation why (to score-decisions-as-made) revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-metadata-2026-11-27.json); aliases revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); relation why (to benchmark-contamination) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal freeze-memory-before-scoring@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
