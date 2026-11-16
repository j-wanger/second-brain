---
name: Harden the grader against the agent's own code
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Keep hidden answers readable only by root and run the agent's code unprivileged with no network. Give each timed run a fresh process, rebuild from source in an empty folder, and sum CPU across the process tree.

## Sources
- notes/items/preferencemodel-com-blog-terminal-bench-4-is-saturated.md: Terminal Bench 4 port fix patterns; CPU summing reads Linux /proc only

## History
- 2026-11-16 b29: created from the Terminal Bench 4 audit post
