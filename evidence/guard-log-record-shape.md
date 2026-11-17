---
name: "A guard log record: decision, closed-set source, reason code, join key"
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Log each permission or guard decision as one record: the decision, a source from a closed set, a reason code, a key that joins it to the call and its result, and content (commands, inputs) off by default.

## Sources
- notes/items/code-claude-com-docs-en-monitoring-usage.md: modelled on Claude Code's per-call tool_decision and safety_event records (sources config, hook, user_permanent, user_temporary, user_abort, user_reject; joined by tool_use_id); schema only

## History
- 2026-11-16 b65: created from Claude Code's monitoring docs
