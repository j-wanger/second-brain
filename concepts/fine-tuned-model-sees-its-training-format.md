---
name: Run a fine-tuned model elsewhere only through its training format
aliases: [harness translation proxy, tool-format adapter]
kind: pattern
parent: tool-interface-is-context
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: keep-own-reasoning-in-turn-history, type: overlaps, why: "shared: history is replayed in the format the model was trained on; differs: that one covers earlier reasoning, this one tool names, results and environment artifacts"}
status: dropped
demoted_to: fine-tuned-model-sees-its-training-format
---
Applied to a model fine-tuned on one harness's tools: to run it under another harness, translate its calls out to the host's tools and the history and results back into its training format, so it sees only its training vocabulary.

## Implementations
- sources/repos/allenai__sera-cli.md: a proxy lets Claude Code drive a model fine-tuned on SWE-agent tools; the system prompt stays one generic line because the serving template injects the training tool definitions (unmeasured)

## History
- 2026-11-17 b112: created from the sera-cli repo study
- 2026-11-18 c: demoted to technique fine-tuned-model-sees-its-training-format on tool-interface-is-context: 'Applied to a model fine-tuned on one harness's tools: translate its calls... into its training format' is a specific way to design the tool 'name, description, parameters, output' for the agent that reads them; one source, a proxy workaround.
