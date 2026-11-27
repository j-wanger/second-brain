---
name: "Choose scaffold or weight changes by need; neither keeps credit traceable by itself"
aliases: ["scaffold or weights", "theta versus Sigma"]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: unattributed-results, role: also}
relations:
  - {to: ablation-ladder, type: supports, why: "ablation can separate the contributions of scaffold or model components where the claim needs it; neither format guarantees it"}
---
Choose scaffold edits (prompts, memory, tools, control logic), weight training or both by need, feasibility and total cost. Neither is inherently reversible or traceable: record versions, and credit the whole tested change unless evidence separates contributions.

## Implementations
- notes/items/arxiv-org-abs-2607-13104.md: a survey of self-improving agents models an agent as weights plus scaffold and states this as a design claim (unmeasured)
- sources/repos/ANative-Lab__EvoAgentX.md: EvoAgentX's SEW serializes a workflow to text (python, yaml, BPMN), has a model rewrite it under a mutation prompt and parses it back, so structure is searched as editable scaffold (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit trains a harness adapter (instructions, skills, memory, tools, sub-agents) deployed through the host's extension points, leaving the harness and model unchanged; weight training and log-probability methods are out, as closed base agents expose neither (unmeasured)
- sources/repos/QoderAI__better-harness.md: self-evolution of prompts, memory, tools or skills changes scaffold artifacts, not model capability, so a scaffold gain is never reported as a capability gain (unmeasured)
- sources/repos/quqxui__RSI-Flow.md: RSI-Flow edits prompts and harness artifacts in separate execution, proposal and evaluation components, compares original and candidate under a fixed protocol, and keeps rollback (unmeasured)
- sources/repos/stanfordnlp__dspy.md: the optimizer guide calls fine-tuning the last lever, its lift over prompt optimizers usually small, sometimes negative, at much larger cost; switch only once prompt-only plateaus and the model is tunable (unmeasured)

## History
- 2026-11-16 b67: created from the self-improving agents survey; no idea compared improving the scaffold with improving the weights
- 2026-11-17 f-b67: statement and name reworded (verifier b67, log 10507): the survey states a comparison, not an order; 'before the model weights' was a sequencing rule the source does not give
- 2026-11-17 b86: refined with EvoAgentX's SEW optimizer; statement unchanged
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b99: refined with the SICA repo study; statement unchanged
- 2026-11-17 f-b96: harness-adapter-evolution-officeqa detached (verifier b96, log 14024): the table has no weight-edit arm; statement unchanged
- 2026-11-17 f-b99: SICA line removed (verifier b99, log 14355): ordering edits within the scaffold by simplicity is not this comparison of scaffold with weights; statement unchanged
- 2026-11-17 f-b103: refined with better-harness's scaffold-versus-capability rule (verifier b103, missed, log 14837)
- 2026-11-17 b126: refined; Implementations line from the agent-eval-harness repo study
- 2026-11-17 b127: few-annotations-prompt-optimization-gain (evidence+) attached from the GEPA repo study; statement unchanged
- 2026-11-17 b127: whole-agent-evolution-arc-gain (evidence+) attached from the GEPA repo study; statement unchanged
- 2026-11-17 b127: system-prompt-only-aime-gain (evidence+) attached from the GEPA repo study; statement unchanged
- 2026-11-17 f-b126: agent-eval-harness line removed (verifier b126, log 17424): holding the model fixed and editing docs compares no scaffold edit with a weight edit; statement unchanged
- 2026-11-18 b150: refined with the RSI-Flow repo study; statement unchanged
- 2026-11-18 c: scaffold-self-improvement-varies-by-task demoted to finding scaffold-self-improvement-varies-by-task, attached here (A measured result ("gain on multi-step coding tasks yet give little on reasoning benchmarks") that limits the scaffold lever improve-scaffold-before-weights prefers; it decides no choice itself.)
- 2026-11-23 b181: refined with the DSPy repo study (cost reason; plateau and tunable-model conditions for switching); statement unchanged
- 2026-11-24 b182: extended the Hermit line with its stated reason for leaving weights out (closed base agents expose no weights or log-probabilities); statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); aliases revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-metadata-2026-11-27.json); relation why (to ablation-ladder) revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
