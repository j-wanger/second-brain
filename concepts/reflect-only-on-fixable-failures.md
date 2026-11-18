---
name: Reflect only on failures the edit could fix
aliases: [failure curation, reflection input curation, cause-gated reflection]
kind: process
parent: verbal-reflection-on-failure
io: {input: failed rollouts with their history, operation: "classify each failure's cause (prompt, harness, environment, run-to-run variance, broken judge); pass only prompt-caused ones to reflection", output: reflection minibatch}
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: retry-only-on-the-cause, type: overlaps, why: "shared: classify a failure's cause before acting on it; differs: that idea decides whether to retry, this one what a reflective optimizer learns from"}
  - {to: self-correction-needs-external-signal, type: supports, why: "a failure from a broken judge or flaky environment is a wrong label the learner should not learn from"}
status: dropped
demoted_to: reflect-only-on-fixable-failures
---
Applied to an optimizer that learns from failures: classify each failure's cause first, and reflect only on those the edited part could fix. Failures from the harness, environment, run-to-run noise or a broken judge waste rollouts and can mislead edits.

## Implementations
- notes/items/arxiv-org-abs-2610-37651.md: GEPA-Curator has a model label each task from its history (mastered, prompt-sensitive, operationally impossible, flaky, evaluator-broken, infrastructure failure, uncertain) and builds the reflection minibatch from the rest
- bound: notes/items/arxiv-org-abs-2610-37651.md: filtering must touch only the reflection input; skipping selection or evaluation cells would bias which variants are kept (the note's inference)
- notes/items/gh-icyaaaww-dsh-soul.md: an ordered regex table routes each correction to one harness component; its own comments show it misroutes some complaints (the case to avoid)
- notes/items/gh-kunchenguid-backpass.md: mistakes caused by the brief or harness are counted apart and never written into project memory (unmeasured)
- notes/items/gh-nousresearch-hermes-agent.md: the memory reviewer never saves environment failures, negative claims about tools, transient errors or untested failed attempts dressed as a workflow; rules from incident reports, unmeasured
- notes/items/slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression.md: an agent takes a red X as ground truth; quarantine flaky tests before it sees results, retry with attribution, and rerun on the base commit (quoted advice, unmeasured)
- notes/items/arxiv-org-abs-2608-06153.md: GSE learns every skill from a failed trace; its best learned skill sorts a defect as value-triggered or state-triggered and routes to a matching test-building procedure
- notes/items/gh-langchain-ai-langmem.md: no prompt edit unless a trajectory failure supports it; minimal edit (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit's failure discipline reads a failure as refuting only the submitted action in the observed state, keeps the surviving readings, and separates a wrong entry, a moved environment and host mis-execution before editing memory (unmeasured)
- sources/repos/anthropics__skills.md: eval-hillclimb.md: once a climb stalls, bucket the remaining failures by cause (artifact gap, grader, harness, structure, variance); only artifact gaps yield to another content round (unmeasured)
- sources/repos/kayba-ai__agentic-context-engine.md: the Agentic Context Engine's action-plan stage sends a failure to a prompt fix only if the agent had the right tools, data and context, otherwise to a code fix (unmeasured)
- sources/repos/kunchenguid__backpass.md: VISION.md: a mistake that belongs to the task harness around a session is counted and set aside, never written into the memory surface (unmeasured)
- sources/repos/langchain-ai__langmem.md: the gradient optimizer recommends minimal prompt edits only when trajectories show failures, with up to 5 reflection steps, and a second call applies them (unmeasured)
- sources/repos/langchain-ai__langmem.md: for a compound system, a classifier names which prompt modules contributed to degraded trajectories, checked against the allowed names, and only those are optimized (unmeasured)
- sources/repos/rsi-gear__gear.md: a proposed harness edit names the causal gap, the editable mechanism and observations that could disprove it, separating missing check, wrong-property check, lost context, ineffective procedure and environment failure (unmeasured)

## History
- 2026-11-16 b19: created from GEPA-Curator as a child of verbal-reflection-on-failure; it adds which failures reflection should see
- 2026-11-16 b19: bound added from GEPA-Curator; statement unchanged
- 2026-11-16 b21: cluster-every-failure-before-proposing (technique) attached from DSH harness evolution; statement unchanged
- 2026-11-16 b21: refined with dsh-soul; statement unchanged
- 2026-11-16 b22: exclude-environment-faults-from-comparisons (technique) attached from Inspect Scout; statement unchanged
- 2026-11-16 b22: broken-environment-judge-inputs (technique) attached from METR inspect-agents; statement unchanged
- 2026-11-16 b27: child localize-the-edit-site created from SkillMorph; statement unchanged
- 2026-11-16 b31: refined with backpass; statement unchanged
- 2026-11-16 b31: refined with Hermes Agent; statement unchanged
- 2026-11-16 b40: refined with Slack's flaky-test post; statement unchanged
- 2026-11-16 f-b56: refined with GSE, moved from induce-routines-from-successes with its finding bank-level-skill-evolution-raised-f1 (verifier b56, logs 8541-8545); statement unchanged
- 2026-11-17 b71: refined with LangMem; statement unchanged
- 2026-11-17 b81: triage-failures-before-skill-edit (technique) attached from Alibaba's skill-up; statement unchanged
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b134: refined with the Agentic Context Engine repo study; statement unchanged
- 2026-11-18 b136: refined with the backpass repo study; statement unchanged
- 2026-11-18 b137: refined with the langmem repo study; statement unchanged
- 2026-11-18 b137: refined with the langmem repo study (module classifier); statement unchanged
- 2026-11-18 b140: Implementations line from the AutoSaddler repo study; statement unchanged
- 2026-11-18 b141: lapse-or-defect-before-rule-edit (technique) attached from the SkillOpt repo study; statement unchanged
- 2026-11-18 f-b140: verifier b140 (log 19168): AutoSaddler line moved to the child localize-the-edit-site; tracing a failure to the controlling harness part is locating the edit site; statement unchanged
- 2026-11-18 f-b140: AutoSaddler line restored: localize-the-edit-site cannot take it within its 250-word cap (verifier b140, log 19168 not applied); statement unchanged
- 2026-11-18 f-fix-b143: microsoft__AutoSaddler line removed (verifier fix-b143, log 19696): both b140 verifiers placed this on locating the edit site, not choosing which failures to reflect on; restoring it on the parent for room repeats the placement error
- 2026-11-18 b153: Implementations line from the Gear repo study; statement unchanged
- 2026-11-18 b155: diverse-failure-sample-by-shape (technique) attached from the lineage-is-memory repo study; statement unchanged
- 2026-11-18 b155: fault-party-before-fault-type (technique) attached from the tau-bench repo study; statement unchanged
- 2026-11-18 f-b136: kunchenguid__backpass line removed (verifier b136, log 18717): the earlier note line already holds harness-caused mistakes kept out of memory
- 2026-11-18 f-b137: langchain-ai__langmem gradient-optimizer line moved to verbal-reflection-on-failure (verifier b137, log 18781): the source does not classify failure causes, which this child adds
- 2026-11-18 f-b137: langchain-ai__langmem classifier line removed (verifier b137, log 18782): localize-the-edit-site already holds the same classifier from the langmem note
- 2026-11-18 c: demoted to technique reflect-only-on-fixable-failures on verbal-reflection-on-failure: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
