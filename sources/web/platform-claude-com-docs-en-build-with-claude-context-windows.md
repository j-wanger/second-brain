---
url: https://platform.claude.com/docs/en/build-with-claude/context-windows
title: "Context windows (Context awareness)"
publisher: "Anthropic"
published: "unknown"
fetched: 2026-11-24
source_type: docs
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Context windows (Context awareness) (Anthropic, unknown).

## Items

### 1. technique: For some Claude models the API gives the total context window in the system prompt and a remaining-capacity update after each tool call; models that don't receive these tags can be given an explicit task budget instead.
url: https://platform.claude.com/docs/en/build-with-claude/context-windows
> In the system prompt of every request, the API gives Claude its total context window:
> After each tool call, the API gives Claude an update on its remaining capacity:
> <system_warning>Token usage: 35000/200000; 165000 remaining</system_warning>
> don’t receive these injected tags. On these models, you can give the model an explicit budget with [task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets), which are in beta.
limits: Documentation of a mechanism; no stated reason for dropping the tags on newer models and no measurement of effect.
decision: context-engineering/8 (mechanism): A shipped push-each-cycle standing channel (context-window budget after every tool call), and its later removal for newer models, bearing on push vs pull.
