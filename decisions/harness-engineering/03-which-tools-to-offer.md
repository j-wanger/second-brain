---
id: harness-engineering/3
theme: harness-engineering
question: Which tools to offer
status: proposed
ideas:
- agent-writes-programs-over-tools
- consolidate-tools-by-task
- extension-placement-sets-its-reach
- promote-actions-the-harness-must-see
- tool-exposure-timing
- write-tools-during-the-task
loose:
- extension-placement-sets-its-reach
---
**Default:** a few tools, each matching a task, not one per endpoint [[consolidate-tools-by-task]]. Start with a shell for breadth and promote an action to a typed tool when the harness must gate, render, audit or parallelize it [[promote-actions-the-harness-must-see]]. Let the agent write and run a small program over its tools each turn, instead of one tool call per model turn [[agent-writes-programs-over-tools]]. How each tool reads to the model is context engineering's decision [[tool-interface-is-context]].
**Why:** overlapping tools distract, and an opaque command string gives the harness no action-specific hook to gate or audit.
**Changes when:** the model is strong: a large menu hurt a weak model, not a strong one [[tool-menu-hurt-weak-model-not-strong]], so consolidation matters less; never cut below the tools the task uses [[below-hot-set-tool-cuts-hurt]]. A stuck model is a timing case: a tool can hurt from step one yet help after repeated failures [[tool-exposure-timing]].

## History
- 2026-11-23: extracted verbatim from themes/harness-engineering.md section 3; ideas placed by the principles dry run (review/principles/)
