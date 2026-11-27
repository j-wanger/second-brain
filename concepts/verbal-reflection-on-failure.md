---
name: Reflect in words after a failure
aliases: [verbal reinforcement, self-reflection]
kind: process
parent: null
theme: context-engineering
io: {input: failed attempt + failure signal, operation: model writes a few sentences on why it failed, output: "diagnosis placed in the next attempt's context"}
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: memory-timing-schedule, type: overlaps, why: "shared: a failure triggers extra context for the retry; differs: this writes a fresh diagnosis, that one brings in stored memory (via memory-on-retry)"}
  - {to: self-correction-needs-external-signal, type: supports, why: checked feedback can ground a diagnosis, but a written reflection is not proof of its cause}
---
After a failed attempt, have the agent write a short diagnosis of why it failed and give that to the next attempt, if it beats the raw log alone. Learning happens in the prompt, not the weights.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion writes a few sentences of first-person diagnosis after failed tests and puts it in the next retry's context
- notes/items/arxiv-org-abs-2505-22954.md: Darwin Godel Machine has a model read one failed task's log and the agent's code, write a problem statement, and the agent edits itself to fix it
- notes/items/arxiv-org-abs-2507-19457.md: GEPA has a reflection model read a few traces with feedback and write a new instruction for one module per iteration
- notes/items/gh-gepa-ai-gepa.md: GEPA's agent proposer gets the parent, the reflective dataset and a history file of every prior iteration's plan and score (unmeasured)
- notes/items/anthropic-com-engineering-building-effective-agents.md: the companion evaluator-optimizer loop regenerates with all previous attempts and the feedback in context; the note infers that may anchor on failed code (unmeasured)
- notes/items/konghq-com-blog-engineering-how-we-used-agentic-ai-to-fix-kong-gateways-flakiest.md: on a recurrence a fresh fixer gets the new failure logs plus every earlier fixer's theory summary, up to an attempt cap (unmeasured)
- notes/items/gh-ace-agent-ace.md: ACE's reflector writes error, root cause, correct approach and key insight against ground truth, and tags each used bullet helpful, harmful or neutral
- notes/items/gh-kayba-ai-agentic-context-engine.md: an agent, evaluate, reflect, update, deduplicate pipeline learns a persistent rule store from traces without fine-tuning; the reflector writes error, root cause, correct approach and key insight (unmeasured)
- +12 more like these: notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md; notes/items/arxiv-org-abs-2610-41433.md; notes/items/gh-caoshiyi-eat.md; notes/items/gh-qodo-ai-qodo-cover.md; sources/repos/MaximeRobeyns__self_improving_coding_agent.md; sources/repos/fallow-rs__fallow.md; sources/repos/haoyuwang99__AgentSpec.md; sources/repos/jennyzzt__dgm.md; sources/repos/qodo-ai__qodo-cover.md; sources/repos/stanfordnlp__dspy.md; sources/repos/yamadashy__repomix.md; sources/repos/langchain-ai__langmem.md
- notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md: secondhand: one orchestrator per flaky test; each fresh fixer forms one hypothesis and passes a summary forward; a cheap verifier polls CI reruns for a pass streak
- notes/items/arxiv-org-abs-2610-41433.md: the authors argue a model-written lesson should beat showing the raw record, not merely no memory, before adoption, since it costs an extra call
- notes/items/gh-caoshiyi-eat.md: EAT: when an agent team stalls, a separate supervisor reads its transcripts, names why it stalled and changes roles, prompts or phases, barred from suggesting any solution; no ablation against fixed teams verified (unmeasured)
- notes/items/gh-qodo-ai-qodo-cover.md: Qodo Cover has a model summarise each failed test's output and puts the failed tests with their summaries into the next generation prompt (unmeasured)
- sources/repos/MaximeRobeyns__self_improving_coding_agent.md: a cheap model writes a critique of 1-2 paragraphs for every benchmark trace, given problem, answer and score, and the self-editing agent reads the archived critiques rather than raw traces (unmeasured)
- sources/repos/fallow-rs__fallow.md: the debugging skill saves a failing command before any change, ranks 3 to 5 falsifiable hypotheses, and after 3 failed fixes writes down their shared premise and questions it (unmeasured)
- sources/repos/haoyuwang99__AgentSpec.md: AgentSpec's self-reflection enforcement re-plans with the violating action and a critique appended to the user input; past a reflection depth of 3 the action is skipped (unmeasured)
- sources/repos/jennyzzt__dgm.md: a separate diagnosis model reads a failing run's log, patch, the hidden test patch and results, and must propose one general improvement, phrased as an issue, that the agent then implements on its own code
- sources/repos/qodo-ai__qodo-cover.md: a second model call writes a short failure analysis from the run's output; failed tests plus that analysis go into the next generation prompt (unmeasured)
- sources/repos/stanfordnlp__dspy.md: after a below-threshold reward, a model assigns blame to each contributing module and writes concrete advice, passed to that module's next attempt as a hint input (unmeasured)
- sources/repos/yamadashy__repomix.md: cross-session notes keep a hypothesis ledger of ideas tried and ruled out, and why, so the next agent does not re-derive the same dead ends (unmeasured)
- sources/repos/langchain-ai__langmem.md: the gradient optimizer recommends minimal prompt edits only when trajectories show failures, with up to 5 reflection steps, and a second call applies them (unmeasured)

## History
- 2026-11-15 b1: created from Reflexion
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: overlap added to memory-on-retry (Compliance Trap)
- 2026-11-16 s2: hub review v2 applied (signed off): hub repeated-mistakes
- 2026-11-16 b6: refined with Darwin Godel Machine; statement unchanged; a written diagnosis of one failure steers each self-edit
- 2026-11-16 b6: refined with GEPA; statement unchanged; reflection-beats-rl-rollouts attached
- 2026-11-16 b8: refined with GEPA; statement unchanged
- 2026-11-16 b12: refined with Building effective agents; statement unchanged
- 2026-11-16 b15: refined with Kong's flaky-test post; statement unchanged
- 2026-11-16 b18: fixed-parent-accumulated-feedback (technique) attached from FrugalEvo; statement unchanged
- 2026-11-16 b21: target-named-failure-classes (technique) attached from the DGM repo; statement unchanged
- 2026-11-16 b22: reflect-failures-and-successes-apart (technique) attached from SkillOpt; statement unchanged
- 2026-11-16 b23: contrastive-pair-reflection (technique) attached from DSPy; statement unchanged
- 2026-11-16 b27: general-rule-reflection-prompt (technique) attached from skilled-proposer; statement unchanged
- 2026-11-16 b28: solver-traces-drive-heuristics (evidence+) attached; statement unchanged
- 2026-11-16 b30: cited-cause-full-rewrite-proposals (technique) attached from Context Language Models; statement unchanged
- 2026-11-16 b31: refined with the ACE repo; statement unchanged
- 2026-11-16 b31: refined with the Agentic Context Engine repo; statement unchanged
- 2026-11-16 b44: known-false-list attached from the reverify repo; statement unchanged
- 2026-11-16 f-b41: agent-rewritten-tool-description-faster (evidence+) attached, moved from practice-on-self-made-tasks (verifier b41, log 5587); statement unchanged
- 2026-11-16 b48: refined with Tian Pan's flaky-tests post; statement unchanged
- 2026-11-16 b52: lesson-did-not-beat-transcript (evidence-) attached and Implementations line from the failure-memory study; rewording proposed; statement unchanged
- 2026-11-16 b53: refined with EAT; statement unchanged
- 2026-11-16 f-b48: tianpan secondhand Kong line removed (verifier b48, log 7193): duplicate of the Kong instance; statement unchanged
- 2026-11-16 f-b52: failure-memory-arms-on-retry (evidence-) attached, moved from raw-value-summary-key (verifier b52, log 7864); statement unchanged
- 2026-11-16 b61: refined with Manus's context-engineering post; statement unchanged
- 2026-11-16 f-b61: Manus Implementations line removed (verifier b61, log 9394): keeping the raw failure trace with no written diagnosis is the alternative this idea argues against, not an instance; statement unchanged
- 2026-11-16 b67: refined with Qodo Cover; statement unchanged
- 2026-11-17 b75: evidence attached from ExLabel; statement unchanged
- 2026-11-17 b99: refined with the SICA repo study; statement unchanged
- 2026-11-17 b109: refined with the ExLabel repo study; statement unchanged
- 2026-11-17 f-b109: ExLabel ablation-script line moved to ablation-ladder (verifier b109, log 15516): an ablation harness is not an instance of writing a diagnosis after failure; statement unchanged
- 2026-11-17 b125: refined with the fallow repo study; statement unchanged
- 2026-11-17 b130: refined with the AgentSpec repo study; statement unchanged
- 2026-11-17 b133: refined with the DGM repo study; statement unchanged
- 2026-11-18 b141: failure-first-patch-merge (technique) attached from the SkillOpt repo study; statement unchanged
- 2026-11-18 b144: refined with the Reflexion repo; reflexion-react-hotpotqa-34-to-53 and reflexion-beat-last-trial-feedback (evidence+) attached; statement unchanged
- 2026-11-18 b150: refined with the Qodo Cover repo study; statement unchanged
- 2026-11-18 f-b144: noahshinn__reflexion line removed (verifier b144, log 19503): the b1 Reflexion paper line already holds this diagnosis from the same system; a paper and its own repo, or a second study of one repository, is not a second source
- 2026-11-18 m-b147: merge repair: an Implementations line an earlier verifier fix removed came back in the union merge; removed again; statement unchanged
- 2026-11-18 b157: refined with the DSPy repo study; statement unchanged
- 2026-11-18 b164: refined with the Repomix repo study; statement unchanged
- 2026-11-18 f-b137: langmem gradient-optimizer line moved here from reflect-only-on-fixable-failures (verifier b137, log 18781), unchanged
- 2026-11-18 c: practice-on-self-made-tasks demoted to technique practice-on-self-made-tasks, attached here (owner accepted in chat 2026-11-18 (consolidation, governing-level test))
- 2026-11-18 c: reflect-only-on-fixable-failures demoted to technique reflect-only-on-fixable-failures, attached here (owner accepted in chat 2026-11-18 (consolidation, governing-level test))
- 2026-11-16 p: owner accepted proposal verbal-reflection-on-failure@b52; statement replaced
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: metadata aligned with the approved verification/7 (review/verification-7-metadata-2026-11-26.json): relation why (to self-correction-needs-external-signal)
