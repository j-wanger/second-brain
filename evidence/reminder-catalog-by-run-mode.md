---
name: Keep one table of which context block reaches which role
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep one table of which injected context block (a per-turn reminder, a rules or memory file) reaches which run mode or session kind, so it is explicit which role sees what.

## Sources
- notes/items/gh-letta-ai-letta.md: letta-code reminder catalog; subagents get a block only through its mode list (unmeasured)
- notes/items/gh-openclaw-openclaw.md: OpenClaw hard-codes which bootstrap files each session kind gets; subagents only the rules file, group, channel, subagent and cron sessions never the memory file (chosen, unmeasured)

## History
- 2026-11-16 b31: created from the Letta repo
- 2026-11-16 b31: statement widened to cover context files as well as reminders (this batch's own item); Sources line from OpenClaw
