---
url: https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode/
title: "What Is Plan Mode?"
publisher: "Armin Ronacher (blog)"
published: "2025-12-17"
fetched: 2026-11-24
source_type: engineering-blog
area: agentic-ui
method: expansion research wave (review/lenses/expand/wave.json); every quote re-fetched verbatim by an independent checker; heading and scope claim-checked
---
Web source: What Is Plan Mode? (Armin Ronacher (blog), 2025-12-17).

## Items

### 1. instance: Inspection of Claude Code's plan mode found it is a prompt-injected markdown plan file with write tools still available and no other enforcement; the author prefers a plan file on disk he can see.
url: https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode/
> A plan in Claude Code is effectively a markdown file that is written into Claude’s plans folder by Claude in plan mode.
> The tools for writing files through the agent’s built-in tools are actually still there.
> There is no other enforcement from what I can tell.
> I feel like I’m more in control of that experience if I have a file on disk somewhere that I can see
limits: One practitioner's reverse-engineering of one tool version as of late 2025; behaviour may have changed.
decision: agent-boundaries/2 (supports): A UI mode that looks like a boundary (planning, read-only) can be prompt-only; the user's mental model of the mode is not a guard.
