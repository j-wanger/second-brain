---
name: Find and kill an agent's leftover processes by an environment tag
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Tag each agent's processes with an environment variable, and after the agent ends, find leftover background processes by that tag in the process table and kill them.

## Sources
- notes/items/gh-caoshiyi-eat.md: EAT scans /proc/*/environ for the tag

## History
- 2026-11-16 b53: created from EAT
