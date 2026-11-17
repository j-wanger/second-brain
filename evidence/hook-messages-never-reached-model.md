---
name: A rule hook's warnings and deny reasons never reached the model
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
A rule hook's warn rules returned only a user-facing message, so the model never saw the warning, and its denies omitted the reason, so the model saw a deny without the rule's text.

## Sources
- notes/items/gh-anthropics-claude-plugins-official.md: read in code against the hooks docs and open issues; not run
- notes/items/gh-anthropics-claude-plugins-official-tree-main-plugins-hookify.md: the hookify plugin itself; warnings go only to systemMessage and blocks carry no permissionDecisionReason, so the model retries blind (open issues claude-code #20747, plugins #6314)

## History
- 2026-11-16 b44: created from the hookify plugin in Anthropic's official plugin directory; a check that blocks without naming the rule gives the agent nothing to act on
- 2026-11-16 b66: Sources line added from the hookify repo study
