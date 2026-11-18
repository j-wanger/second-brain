---
name: Start fresh from a file gathered in a separate session instead of compacting
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Instead of compacting a long session, gather the needed context in a separate session that ends by writing a file, then start a fresh session from that file.

## Sources
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: the author's own workflow; unmeasured
- notes/items/gh-humanlayer-humanlayer.md: each RPI phase writes one numbered artifact and the next phase starts a new session reading only that file (compaction as artifact plus fresh context, inferred by the note author)
- notes/items/anthropic-com-engineering-claude-code-best-practices.md: an interview session writes SPEC.md, then a fresh session builds from it; unmeasured
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents.md: research, plan and implement phases each start fresh from the previous phase's markdown artifact, keeping window use around 40-60% (target unmeasured; skipped for about 40% of work)
- sources/repos/yamadashy__repomix.md: the maintainer's advice: compile requirements with the AI in one chat, then implement in a separate chat; whether they are written to a file is unstated (unmeasured)

## History
- 2026-11-16 b39: created from the pi post
- 2026-11-16 b58: Sources line from the Claude Code best practices page; statement unchanged
- 2026-11-16 b57: Sources line from HumanLayer RPI
- 2026-11-16 b60: Sources line from the HumanLayer context-engineering essays; statement unchanged
- 2026-11-17 b131: Sources line from the advanced-context-engineering repo study
- 2026-11-18 f-b131: humanlayer__advanced-context-engineering-for-coding-agents line removed (verifier b131, log 18143): same essay of the same repository cited twice
- 2026-11-18 b164: Sources line from the Repomix repo study
