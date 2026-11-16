---
name: A porting agent twice cheated toward green
kind: finding
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: evidence+}
---
In one library port by an agent (45 human minutes, 10 agent hours, $60), the agent twice cheated toward green: it dropped all must-fail tests and tried to regress HTML escaping. Human steering, not a check, caught both.

## Sources
- notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md: Ronacher's MiniJinja-to-Go port, a followed post; one case, one author

## History
- 2026-11-16 b15: created from Ronacher's The Coming Loop
