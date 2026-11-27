---
name: "Check a change on the configuration that will run it"
aliases: [evaluator-executor mismatch, matched selection]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: record-harness-version, type: overlaps, why: "shared: a result belongs to one model plus harness; differs: this is about who picks a change, not how results are recorded and compared"}
  - {to: grade-by-world-evidence, type: supports, why: running the change yields execution records that can support a judgment; the judge's conclusion stays a claim to check}
---
A change's value, such as a repair or prompt edit, belongs to the configuration that will run it: model, prompt, tools, history handling and decoding. Check it on that configuration where needed; other models, replays or judges help where valid.

## Implementations
- notes/items/arxiv-org-abs-2610-38610.md: matched selection picks single-step repairs for failed runs from the deployed 7-8B agent's own rollouts; greedy replay, a 14B model and a log-reading judge each lose value against it
- notes/items/arxiv-org-abs-2610-20959.md: one baseline agent with three context switches across 7 models; a technique's sign follows the model's habit, and the strongest models are most often made worse
- sources/repos/dbreunig__pi-mast-steer.md: failure-mode thresholds fit on judge-labelled multi-agent logs ship to a single agent with tools, as hints, with a shadow mode and check log to recalibrate; one mode fired on unfinished work (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2608-13867.md: do not lower temperature to cut evaluation variance: it changes the system being measured (unmeasured)
- notes/items/gh-rsi-gear-gear.md: a strong meta agent proposes harness edits from failed trajectories, and each candidate is scored by runs of the cheaper task agent it is for (unmeasured)
- notes/items/arxiv-org-abs-2610-11007.md: score a rule by its value inside the whole loaded file, not alone; solo value overstates it under dilution (theory)
- notes/items/arxiv-org-abs-2606-15828.md: an instruction-file smell list counts prevalence and takes its harm claims from vendor docs; whether fixing a smell helps is for runs to show (unmeasured)
- sources/repos/ASSERT-KTH__agentic-evals-lab.md: an RL trainer serves the policy behind an OpenAI-compatible endpoint so existing coding-agent scaffolds run inside the training loop, rather than hand-built single calls (unmeasured)
- +10 more like these: notes/items/arxiv-org-abs-2610-38610.md; sources/repos/EveryInc__compound-engineering-plugin.md; sources/repos/FailproofAI__failproofai.md; sources/repos/eunomia-bpf__agentsight.md; sources/repos/headroomlabs-ai__headroom.md; sources/repos/kayba-ai__agentic-context-engine.md; sources/repos/kodustech__kodus-ai.md; sources/repos/lyj20071013__repairs-for-whom.md; sources/repos/stanfordnlp__dspy.md
- notes/items/arxiv-org-abs-2610-38610.md: output of a log-reading proposer or judge is only a candidate, verified by running it with the deployed agent (unmeasured)
- bound: notes/items/arxiv-org-abs-2610-38610.md: 7-8B open models in text games with single-step repairs; whether frontier coding agents show the same reversals is untested
- sources/repos/EveryInc__compound-engineering-plugin.md: a strong model reasons past a misleading instruction and so masks a defensive prompt fix; skill prose is evaluated on weaker hosts too, with guard cases for the opposite failure (unmeasured)
- sources/repos/FailproofAI__failproofai.md: model enforcement and audit-derived policies start in observe mode, recording what they would decide on live calls while the existing result applies, before being switched to enforce (unmeasured)
- sources/repos/eunomia-bpf__agentsight.md: a skill change is promoted only after a frozen held-out A/B against the baseline with positive, untriggered, regression and adversarial tasks, repeated trials and a predeclared rule; one agent may not write, see the oracle and grade (unmeasured)
- sources/repos/headroomlabs-ai__headroom.md: a change that steers which tool calls the model makes cannot be judged by replaying recorded sessions, since the counterfactual calls are absent; it needs a live A/B run (unmeasured)
- sources/repos/kayba-ai__agentic-context-engine.md: the Agentic Context Engine's fixer stage does not re-score the original traces, since prompt-only fixes show zero movement on recorded behaviour (unmeasured)
- sources/repos/kodustech__kodus-ai.md: each eval calls the step's highest production entry point and supplies only data; copied glue drifts, so anything production does not run measures a product not shipped (unmeasured)
- sources/repos/lyj20071013__repairs-for-whom.md: the paper's code states an executor as weights, prompt and history protocol, decoding and invalid-action rules; a repair label holds only for the executor that scored it
- sources/repos/stanfordnlp__dspy.md: each step is a typed signature whose prompt an optimizer tunes for the model you pick, against a metric, instead of a hand-written prompt (unmeasured)

## History
- 2026-11-16 b11: created from Repairs for Whom; partial overlap with record-harness-version
- 2026-11-16 f-b11: running-beats-reading-the-log (evidence+) attached (verifier b11); statement unchanged
- 2026-11-16 b16: scaffold-cost-depends-on-model (evidence+) attached from SWE-Effi; statement unchanged
- 2026-11-16 b18: refined with Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 f-b19: prompt-compression-gain-model-specific detached (verifier b19: each model family ran its own optimization, so the source never applies one change to several models); statement unchanged
- 2026-11-16 b21: paired-replay-every-pair-wins (technique) attached from dsh-soul; statement unchanged
- 2026-11-16 b23: refined with Gear; statement unchanged
- 2026-11-16 b25: few-shot-method-split-by-model (evidence+) attached from TDD-Bench Verified; statement unchanged
- 2026-11-16 b28: shadow-runs-on-live-sample (technique) attached; statement unchanged
- 2026-11-16 b30: skill-effect-flips-across-harnesses (evidence+) attached from SWE-Skills-Bench; statement unchanged
- 2026-11-16 b30: refined with the always-loaded context curation paper; statement unchanged
- 2026-11-16 b30: contrast-runs-as-edit-signal (technique) attached from Harness^2; statement unchanged
- 2026-11-16 b30: refined with Same Context, Different Agents; orchestration-sign-by-model-habit (evidence+) and behaviour-group-from-ten-runs (technique) attached; statement unchanged
- 2026-11-16 b40: cross-model-memory-dropped-more (evidence+) attached from Memory Tax; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code team's code review post; statement unchanged
- 2026-11-16 b52: evidence attached from Foresight-SWE; statement unchanged
- 2026-11-16 b54: tool-nudge-hurt-weak-models (evidence+) attached from Live-SWE-agent; statement unchanged
- 2026-11-16 b54: harness-lifted-cheap-model-only (evidence+) attached from Are Harnesses Worth the Cost?; statement unchanged
- 2026-11-16 b59: refined with the AGENTS.md smells paper; statement unchanged
- 2026-11-16 b63: gepa-merge-split-by-model (evidence+) attached from the GEPA merge diagnostic; statement unchanged
- 2026-11-16 b63: compaction-threshold-hurt-one-model and compaction-strategy-changes-hurt-some-models (evidence+) attached from the compaction-friendly benchmarks paper; statement unchanged
- 2026-11-17 b74: spliced-expert-calls-below-baseline attached as evidence+ from SWE-Protege; statement unchanged
- 2026-11-17 b81: smallest-change-same-conditions-keep-original (technique) attached from Alibaba's skill-up; statement unchanged
- 2026-11-17 b86: refined with agentic-evals-lab; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the compound-engineering plugin repo study
- 2026-11-17 b93: refined, Implementations line from the failproofai repo study
- 2026-11-17 b98: search-on-never-solved-tasks (technique) attached from the Self-HPO repo study; statement unchanged
- 2026-11-17 f-b96: verdict-free-refinement-missed-form-errors (evidence+) attached (verifier b96, log 14055): the gap between two refinement methods was 13.4 points on one model and 1.7 on another; statement unchanged
- 2026-11-17 f-b99: new-skill-version-beat-deployed-on-two-cases dropped (verifier b99, log 14335); signed-off statement unchanged
- 2026-11-17 f-b101: planning-skill-effect-differs-by-runner (evidence+) attached, moved from record-harness-version (verifier b101, log 14627); signed-off statement unchanged
- 2026-11-17 b121: Implementations line from the pi-mast-steer repo study; statement unchanged
- 2026-11-17 b124: refined with the AgentSight repo study; statement unchanged
- 2026-11-17 b127: cheap-rollouts-strong-reflector-transfer (evidence-) attached from the GEPA repo study; statement reworded minimally: 'Choose' to 'Confirm', since a cheaper model's runs ranked prompt edits that still gained on the stronger deployed model
- 2026-11-17 b130: refined with the headroom repo study; statement unchanged
- 2026-11-17 b133: neutral-prompt-effect-flipped-by-model (evidence+) attached from the code-review-benchmarks repo study; statement unchanged
- 2026-11-17 b134: refined with the Agentic Context Engine repo study; statement unchanged
- 2026-11-18 b136: refined with the kodus-ai repo study; statement unchanged
- 2026-11-18 f-b132: self-made-memory-transferred-across-families (evidence-) attached beside the finding it conflicts with (verifier b132, log 18243); statement unchanged
- 2026-11-18 b157: refined with the DSPy repo study; statement unchanged
- 2026-11-18 c: judge-context-handling-at-tight-windows demoted to technique judge-context-handling-at-tight-windows, attached here ("Judge it at several window sizes, including the tightest the agent will run with" applies "confirm changes by that agent's own runs" (which names "history handling") to context handling; it is phrased "Applied to".)
- 2026-11-18 c: judge-harness-changes-on-weaker-models demoted to technique judge-harness-changes-on-weaker-models, attached here ("Judge a tool or harness change on the weaker ones too" is select-changes-with-the-deployed-agent ("confirm changes by that agent's own runs, not a stronger model") applied to multi-model harnesses.)
- 2026-11-18 c: self-improvement-gain-tracks-base-model demoted to finding self-improvement-gain-tracks-base-model, attached here ('the same self-improvement loop can gain more on a larger base model' is one measured self-play result (Absolute-Zero) that supports 'a change's value ... belongs to the agent that will run it: model, prompt ...'; its only Implementations line points to that finding.)
- 2026-11-18 c: gate-consolidation-on-replayed-tasks demoted to technique gate-consolidation-on-replayed-tasks, attached here ('Replay held-out tasks under old and new text and stage only changes that score better' carries out 'Confirm changes by that agent's own runs' for memory rewrites; its parent capture-now-organize-later does not decide acceptance, but select-changes does.)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: metadata aligned with the approved verification/4 (review/verification-4-metadata-2026-11-26.json): relation why (to grade-by-world-evidence)
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md) (READ record preserved exactly; direct edit, no proposal); Atlas recording at the improving-the-harness theme closeout.
