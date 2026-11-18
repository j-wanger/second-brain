---
name: Cap child-session spawn depth and concurrency in the control plane
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Cap how deep an agent's child sessions may spawn (a maximum depth of 2) and how many run at once, in the control plane rather than the agent.

## Sources
- notes/items/builders-ramp-com-post-why-we-built-our-background-agent.md: Open-Inspect session-child-spawn.ts; the original post says no limit is needed; unmeasured
- sources/repos/kayba-ai__agentic-context-engine.md: RR_DESIGN.md: at max depth 2 the recurse tool is not registered; each child gets its own sandbox and max(10_000, half the remaining tokens) (unmeasured)
- sources/repos/open-inspect__background-agents.md: packages/control-plane/src/routes/session-child-spawn.ts: MAX_SPAWN_DEPTH = 2, plus total and concurrent child limits per parent (unmeasured)
- sources/repos/parcadei__Continuous-Claude-v3.md: claude_spawn.py increments a DEPTH_LEVEL variable and refuses a spawn at depth 3, with soft and hard caps of 50 and 100 concurrent agents; the cap sits in the spawn script, not the agent (unmeasured)

## History
- 2026-11-16 b34: created from the Ramp background agent post
- 2026-11-17 b134: Sources line from the Agentic Context Engine repo study
- 2026-11-18 b146: Sources line from the Open-Inspect repo study
- 2026-11-18 b148: Sources line from the Continuous-Claude-v3 repo study
