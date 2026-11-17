---
name: Find and kill an agent's leftover processes by an environment tag
status: dropped
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Tag each agent's processes with an environment variable, and after the agent ends, find leftover background processes by that tag in the process table and kill them.

## Sources
- notes/items/gh-caoshiyi-eat.md: EAT scans /proc/*/environ for the tag

## History
- 2026-11-16 b53: created from EAT
- 2026-11-16 f-b53: dropped (verifier b53, log 7968): no idea states that a harness must clean up processes an agent leaves running, and limits-outside-the-agent is about budget and stop switch; attach-to-nearest is not allowed and one repo's mechanism is too thin to found an idea
