---
type: problem
name: agent misuses its tools
aliases: []
status: proposed
---
An agent picks the wrong tool, passes malformed arguments, floods its context with tool output, or misreads what the output says.

## Ideas
- agent-writes-programs-over-tools
- consolidate-tools-by-task
- fine-tuned-model-sees-its-training-format
- keep-own-reasoning-in-turn-history
- remove-false-cue-before-adding-instruction
- represent-prompt-data-for-the-model
- return-what-the-agent-would-forget
- see-the-set-before-a-sweeping-action
- tool-exposure-timing
- tool-interface-is-context

## Also relevant
- extension-placement-sets-its-reach
- promote-actions-the-harness-must-see

## History
- 2026-11-16 f-b49: accepted from hubs/proposed (verifier b49, hub proposal): picking the wrong tool or passing bad arguments is a failure no existing hub sentence covers (context-budget covers only flooding), and tool-interface-is-context and consolidate-tools-by-task sit under it; verifier's neutral wording drops 'shaped for programmers', the source's cause; tool-output-states-its-limits stays in missing-information; unsigned
