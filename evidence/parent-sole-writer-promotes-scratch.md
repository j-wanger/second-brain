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
- sources/repos/cloudflare__security-audit-skill.md: SKILL.md; sub-agents get the selected prompt blocks copied verbatim and return one JSON object

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
- 2026-11-17 b119: Sources line from the security-audit-skill repo study; statement unchanged
