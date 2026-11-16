---
name: Cap child-session spawn depth and concurrency in the control plane
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Cap how deep an agent's child sessions may spawn (a maximum depth of 2) and how many run at once, in the control plane rather than the agent.

## Sources
- notes/items/builders-ramp-com-post-why-we-built-our-background-agent.md: Open-Inspect session-child-spawn.ts; the original post says no limit is needed; unmeasured

## History
- 2026-11-16 b34: created from the Ramp background agent post
