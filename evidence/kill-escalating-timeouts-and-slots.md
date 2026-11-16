---
name: Bound every agent command with a killing timeout, memory caps and slots
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Wrap every agent build and test command in a timeout that escalates to SIGKILL after a grace period, cap memory through the OS, and limit concurrent builds with lock slots that detect nesting so a nested call cannot deadlock.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: the built repo's AGENTS.md, run_limited.sh and cargo_agent.sh; unmeasured

## History
- 2026-11-16 b34: created from the self-driving codebases post
