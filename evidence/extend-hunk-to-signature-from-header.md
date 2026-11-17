---
name: Extend each hunk up to its enclosing signature, without a parser
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before a one-shot review call, extend each diff hunk upward until it reaches the enclosing function or class signature named in the hunk header, at most 10 extra lines, with no parser.

## Sources
- notes/items/gh-the-pr-agent-pr-agent.md: PR-Agent dynamic context, process_patch_lines, max_extra_lines_before_dynamic_context = 10; unmeasured

## History
- 2026-11-16 f-fix-b55: created (verifier fix-b55, log 8998): PR-Agent's parser-free, capped hunk extension is its own technique, not a line on keep-loaded-context-small, which concerns context loaded every turn
