---
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
title: "Prompting best practices: Context awareness and multiwindow workflows"
publisher: "Anthropic"
published: "unknown"
fetched: 2026-11-24
source_type: docs
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Prompting best practices: Context awareness and multiwindow workflows (Anthropic, unknown).

## Items

### 1. instance: When the harness compacts context or lets the agent save state, the vendor advises telling a context-aware model so, since otherwise it may try to close its work as it nears the context limit
url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
> If you are using Claude in an agent harness that compacts context or allows saving context to external files (as in Claude Code), consider adding this information to your prompt so Claude can behave accordingly. Otherwise, Claude might sometimes naturally attempt to bring its work to a close as it approaches the context limit.
> Therefore, do not stop tasks early due to token budget concerns.
limits: Vendor guidance, unmeasured; applies to models with context awareness (Sonnet 5, Sonnet 4.6, Sonnet 4.5, Haiku 4.5).
decision: context-engineering/8 (condition): States when pushed standing misleads: if the budget is not really terminal (compaction/state saving), the agent must be told, or pushed standing triggers early wrap-up.
