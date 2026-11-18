---
name: An advisory context hook never blocks and exits quietly on error
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
A hook that only adds context, such as search hits before a search tool, never blocks: it exits 0 silently on any error or deadline. Count separately whether its context arrived, since the silence hides failure.

## Sources
- notes/items/gh-deusdata-codebase-memory-mcp.md: src/cli/hook_augment.c; this silence hid a 0 of 24 delivery failure
- sources/repos/CapeOfGoodCode__prepush-ci.md: post_push_hook.py returns 0 whatever happens within a 15-second budget, 30-second setting timeout as backstop; it acts on the result ref, not the command string
- sources/repos/DeusData__codebase-memory-mcp.md: the hook queries a pure SQLite symbol search, limit 5, so it stays cheap before every search call
- sources/repos/basicmachines-co__basic-memory.md: every memory hook failure exits cleanly and an empty checkpoint is skipped (unmeasured)
- sources/repos/sumanyumuku98__Nerveplane.md: src/cli/hook.ts, a PreToolUse hook injects unread high-severity coordination warnings and messages before an edit and always exits 0 (unmeasured)

## History
- 2026-11-17 b84: created from codebase-memory-mcp
- 2026-11-17 b90: Sources line from the prepush-ci repo
- 2026-11-17 b91: Sources line added, from the codebase-memory-mcp repository
- 2026-11-17 b116: Sources line from the Basic Memory repo note; statement unchanged
- 2026-11-17 f-b116: Basic Memory line drops 'nothing counts whether the context arrived' (verifier b116: the source does not state it)
- 2026-11-18 b158: Sources line from the Nerveplane repo study; statement unchanged
