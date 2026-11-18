---
name: Budget a run in agent calls, with checking calls reserved first
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count the budget as agent invocations and reserve critic and verifier calls before any worker launches; if the reserve runs out, the run ends incomplete with a named reason, never silently thinned.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: SKILL.md cost budget
- sources/repos/cloudflare__security-audit-skill.md: SKILL.md; profiles change breadth and redundancy, never the evidence bar

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
- 2026-11-17 b119: Sources line from the security-audit-skill repo study; statement unchanged
