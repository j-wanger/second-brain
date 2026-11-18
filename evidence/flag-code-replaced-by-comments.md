---
name: Flag an edit that replaces code with a comment of similar size
kind: technique
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: technique}
---
After each edit to a non-doc file, a hook flags code replaced by comment-only text of similar size, a likely placeholder rather than a deletion, and exits 2 telling the agent to delete code cleanly instead.

## Sources
- sources/repos/carlrannaberg__claudekit.md: cli/hooks/check-comment-replacement.ts; unmeasured

## History
- 2026-11-17 b117: created from the claudekit repo study
