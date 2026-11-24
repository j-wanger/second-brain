---
url: https://platform.claude.com/docs/en/build-with-claude/task-budgets
title: "Task budgets"
publisher: "Anthropic"
published: "unknown"
fetched: 2026-11-24
source_type: docs
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Task budgets (Anthropic, unknown).

## Items

### 1. technique: An advisory per-loop token budget is shown to the model as a server-injected running countdown; a budget clearly too small (e.g. 20,000 tokens for a multihour task) can make the model decline, over-scope down or stop early
url: https://platform.claude.com/docs/en/build-with-claude/task-budgets
> The model receives a running countdown and uses it to prioritize work and finish gracefully as the budget is consumed.
> Claude receives a budget-countdown marker injected server-side throughout the conversation.
> **A budget that is too small for the task can cause refusal-like behavior.** When Claude receives a budget that is clearly insufficient for the work being asked (for example, a 20,000-token budget for a multihour agentic coding task), it might decline to attempt the task at all, scope it down aggressively, or stop early with a partial result rather than start work it cannot complete.
> Set a generous budget and let the model self-regulate against the countdown rather than trying to mirror it client-side.
> Task budgets are a **soft hint, not a hard cap**.
limits: Vendor docs, beta feature; no published measurements; behaviour stated for supported Claude models only; not available in Claude Code.
decision: context-engineering/8 (condition): Product mechanism pushing budget standing continuously, with a stated condition: pushed standing against a too-small budget causes premature stops or refusal.
