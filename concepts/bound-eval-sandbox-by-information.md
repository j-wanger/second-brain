---
name: Bound an eval sandbox by information, not by commands
aliases: [information boundary, deny-list sandbox lags]
kind: principle
parent: freeze-memory-before-scoring
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: guard-the-boundary-out-of-reach, type: borrows_from, why: "one enforced boundary instead of rules the actor can route around"}
---
Applied to the eval environment: decide what information the question permits and enforce that at one boundary, such as the workspace. An agent searches its whole environment, so a list of denied commands always lags its routes to the answer.

## Implementations
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: an eval tool runs each trial in a fresh container, grades in a separate one, stages hidden grader files only after the agent finishes and keeps grader credentials apart; its docs describe no probes of that boundary (unmeasured)
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench runs hidden tests from the same repo tree in the agent's own workspace with no container, so an agent with filesystem access could read them (the case to avoid, inferred)
- notes/items/gh-tintinweb-pi-subagents.md: a child's worktree isolation is a git worktree only, sharing host, network and home directory, so it is no information boundary (the case to avoid)

## History
- 2026-11-16 b10: created from the eval-sandbox post as a child of freeze-memory-before-scoring; adds the environment, not only memory or helpers, as a leak path, and the information boundary as the control
- 2026-11-16 b13: refined with SpecBench; statement unchanged
- 2026-11-16 b14: hidden-tests-symlinked-back (evidence+) attached from R2E-Gym; statement unchanged
- 2026-11-16 b15: refined with tintinweb/pi-subagents; statement unchanged
- 2026-11-16 b15: denied-reads-flag-contamination (technique) attached from Anthropic's sandboxing post; statement unchanged
- 2026-11-16 b16: logs-showed-shortcuts-scores-hid (evidence+) attached from the Holistic Agent Leaderboard; statement unchanged
