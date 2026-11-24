---
url: https://engineering.atspotify.com/2025/11/context-engineering-background-coding-agents-part-2
title: "Background Coding Agents: Context Engineering (Honk, Part 2)"
publisher: "Spotify Engineering"
published: "2025-11"
fetched: 2026-11-24
source_type: engineering-blog
area: agentic-coding
method: expansion research wave (review/lenses/expand/wave.json); every quote re-fetched verbatim by an independent checker; heading and scope claim-checked
---
Web source: Background Coding Agents: Context Engineering (Honk, Part 2) (Spotify Engineering, 2025-11).

## Items

### 1. instance: Spotify keeps its background migration agent (about 50 migrations, most PRs merged) to a few tools because more tools add unpredictability; git subcommands are exposed selectively (never push), and prompts state when not to act.
url: https://engineering.atspotify.com/2025/11/context-engineering-background-coding-agents-part-2
> We keep our background coding agent very limited in terms of tools and hooks
> The more tools you have, the more dimensions of unpredictability you introduce.
> This allows us to selectively expose git subcommands (e.g., never push or change origin)
> It helps to clearly state in the prompt when _not_ to take action.
> we’ve applied for about 50 migrations and the majority of the background agent PRs merged into production.
limits: Single company; no structured evaluation of prompts or models (authors admit); migration tasks only.
decision: harness-engineering/3: consolidate-tools-by-task (supports): Deliberate minimal tool set with stated reason (unpredictability) and task-shaped verify tool in a production fleet agent.
