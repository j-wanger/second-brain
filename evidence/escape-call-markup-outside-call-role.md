---
name: Escape call markup that appears outside call messages
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
In fine-tuning data, HTML-escape function-call markup that appears in any message other than a function-call message, so the model is never taught to emit calls in the wrong role.

## Sources
- sources/repos/neulab__agent-data-protocol.md: escape_function_call_patterns in agents/openhands_v0/std_to_sft.py; AGENTS.md role rule

## History
- 2026-11-18 b144: created from the Agent Data Protocol repo
