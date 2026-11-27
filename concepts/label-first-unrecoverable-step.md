---
name: "Diagnose a failed run from its cited events"
aliases: [critical step, first unrecoverable step, root-cause localization]
kind: process
parent: error-analysis-before-evaluators
theme: evaluation
io: {input: "one failed trajectory", operation: "cite the events supporting an explanation; keep the first mistake, first visible symptom and point beyond recovery apart; allow several, disputed or unknown causes; check label reliability before consequential reliance", output: "an evidence-based diagnosis per failed run, with its uncertainty"}
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
Applied to one failed run: explain the failure from cited events, keeping the first mistake, first visible symptom and point beyond recovery apart. Allow several, disputed or unknown causes, and check a label's reliability before consequential reliance.

## Implementations
- notes/items/arxiv-org-abs-2602-02475.md: AgentRx names the first unrecoverable step and one of 9 categories per failed trajectory, on a 170-trajectory benchmark with human labels
- notes/items/arxiv-org-abs-2604-11641.md: CodeTraceBench traces back from the failing test to the first wrong decision, typed from a fixed list
- bound: notes/items/research-google-pubs-de-flake-your-tests-automatically-locating-root-causes-of-f.md: the first divergence point often marks the symptom, while the fix belongs elsewhere, such as a timeout constant (no count given)
- notes/items/arxiv-org-abs-2509-25370.md: AgentDebug names the earliest critical step, its module and error type in a failed run, then restarts the agent from that step with targeted advice
- notes/items/gh-icyfeather233-awesome-llm-agent-trajectory-analysis.md: a TSE 2026 survey frames step-level attribution as the earliest step whose fix would avert the failure, and agent-level attribution as the agent owning that step
- notes/items/arxiv-org-abs-2505-00212.md: Who&When labels the decisive error, the (agent, step) whose fix alone would flip fail to pass, taking the earliest if several; humans approximated it without rerunning
- sources/repos/ag2ai__Agents_Failure_Attribution.md: the Who&When repo releases 184 failed multi-agent traces, each labelled with the responsible agent, the decisive error step and a reason
- sources/repos/open-compass__AgentCompass.md: an annotator lists every error step under 11 types and marks key_error only where a traceable causal chain reaches the final failure; recovered errors stay listed but not key (unmeasured)
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: a blinded reviewer gets raw ordered events with no post hoc narrative and must cite the supporting event apart from downstream symptoms; if it cannot, the trace or taxonomy fails (unmeasured)

## History
- 2026-11-16 b29: created from AgentRx as a child of error-analysis-before-evaluators (adds: the unrecoverable step, not the first error, per run)
- 2026-11-16 b42: statement reworded minimally ("if any") after failed-runs-end-looking-fine (evidence-): about 43% of failed runs had no single turning point
- 2026-11-16 b43: evidence attached from the dynamic-concurrency study; statement unchanged
- 2026-11-16 b48: bounded with Google's Flakiness Debugger paper; statement unchanged
- 2026-11-16 b50: refined with AgentDebug; critical-step-detection-weak and earliest-error-labels-moderate-agreement (evidence-) and module-grouped-error-taxonomy (technique) attached; statement unchanged
- 2026-11-16 b51: decisive-error-before-lock-in-before-signal (evidence+) and recoverability-replay (technique) attached from Failure as a Process; statement unchanged
- 2026-11-16 b66: refined with the trajectory-analysis survey; statement unchanged
- 2026-11-17 b76: refined with Who&When; statement unchanged
- 2026-11-17 b79: inject-failure-into-passing-run (technique), whole-trace-read-beat-stepwise (evidence+), judges-name-symptom-not-cause, attribution-falls-with-trace-length and gold-answer-pulled-judge-to-symptom (evidence-) attached from Who&When Pro; statement unchanged
- 2026-11-17 b83: statement restored to the signed-off text (lint: the Atlas sign-off holds the wording without "if any"); the b42 wording filed as a rewording proposal
- 2026-11-17 b84: statement restored to the signed-off text (lint: signed-off statement changed); b42's 'if any' filed with ./sb propose
- 2026-11-17 b85: statement restored to the signed-off text (lint: the b42 "if any" rewording postdated nothing the owner signed); that rewording filed with ./sb propose
- 2026-11-17 b86: statement restored to the signed-off text (lint); the b42 ', if any,' wording filed with ./sb propose
- 2026-11-17 f-b82: signed-off statement restored to the signed text (lint); the b42 wording with 'if any' filed with ./sb propose for the owner
- 2026-11-17 b110: refined with the Who&When repo study; three-attribution-judge-protocols (technique) attached; statement unchanged
- 2026-11-18 b141: step-then-category-failure-judge (technique) attached from the AgentRx repo study; statement unchanged
- 2026-11-18 b145: refined with the AgentCompass repo study; statement unchanged
- 2026-11-18 b155: refined with the engineering-reliable-coding-agents repo study; compaction-fixture-one-event-four-gates (evidence+) attached; statement unchanged
- 2026-11-16 p: owner accepted proposal label-first-unrecoverable-step@f-b82; statement replaced
- 2026-11-27 evaluation closeout: io.operation revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); io.output revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal label-first-unrecoverable-step@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-idea-rewordings-2026-11-26.md) after the accepted rewording was pulled.
