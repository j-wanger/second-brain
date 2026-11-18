---
name: "Run a fine-tuned model elsewhere only through its training format"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
To run it under another harness, translate its calls out to the host's tools and the history and results back into its training format, so it sees only its training vocabulary.

## Sources
- sources/repos/allenai__sera-cli.md: a proxy lets Claude Code drive a model fine-tuned on SWE-agent tools; the system prompt stays one generic line because the serving template injects the training tool definitions (unmeasured)

## History
- 2026-11-18 c: demoted from idea fine-tuned-model-sees-its-training-format: 'Applied to a model fine-tuned on one harness's tools: translate its calls... into its training format' is a specific way to design the tool 'name, description, parameters, output' for the agent that reads them; one source, a proxy workaround.
