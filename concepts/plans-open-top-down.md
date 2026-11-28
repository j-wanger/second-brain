---
name: "Fit a plan's opening to what the review needs"
aliases: [top-down plans]
kind: pattern
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
A plan for review often needs the goal, constraints, approach and meaningful tradeoffs before low-level decisions; a flat list of low-level decisions is hard to review as a plan. No fixed plan template is required.

## Implementations
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: a Codex plan was a flat list of low-level decisions with no top-down structure; the author asks for top-down plans as a default (anecdote)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: Claude Code's plan mode requires the plan to begin with a Context section (why the change, what prompted it, intended outcome), give only the recommended approach, and include a verification section (unmeasured)
- sources/repos/obra__superpowers.md: the writing-plans skill requires every plan to start with a fixed header (one-sentence Goal, 2-3 sentence Architecture, Tech Stack) before any task (unmeasured)

## History
- 2026-11-17 f-b73: created (verifier b73, log 11241): the b73 none line's store_gap said no idea covers plan structure, which makes the outcome new
- 2026-11-24 b182: effect-naming-cut-mechanism-items-in-plan-summary attached as evidence+ from the compound-engineering repo study; statement unchanged
- 2026-11-24 b182: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-24 b182: refined with the superpowers repo study; statement unchanged
- 2026-11-24 f-b182: verifier b182 (log 23331): Claude Code line now says the plan must include a verification section, not end with one; the prompt sets no position; statement unchanged
- 2026-11-27 review-surface closeout: statement and display name revised per review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; review/review-surface-2-idea-rewordings-2026-11-27.md); Atlas recording at the review-surface theme closeout.
