---
name: Sub-agents write scratch; only the parent promotes to shared files
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
Only the parent agent writes shared files. Each sub-agent writes to its own scratch folder, and parent-side code promotes files with a no-follow copy (link count one, size checked twice).

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: SKILL.md; an 11-step no-follow copy procedure

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
