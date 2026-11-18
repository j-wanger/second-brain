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
- sources/repos/humanlayer__advanced-context-engineering-for-coding-agents.md: second study: ace-fca.md designs the whole workflow around compaction into research, plan and progress files, keeping utilization around 40%-60% (unmeasured)

## History
- 2026-11-16 b39: created from the pi post
- 2026-11-16 b58: Sources line from the Claude Code best practices page; statement unchanged
- 2026-11-16 b57: Sources line from HumanLayer RPI
- 2026-11-16 b60: Sources line from the HumanLayer context-engineering essays; statement unchanged
- 2026-11-17 b131: Sources line from the advanced-context-engineering repo study
