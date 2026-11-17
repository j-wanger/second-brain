---
name: Store each ruling as a rule record a hook re-reads on every call
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Turn a natural-language ruling into a data record (event, matcher, warn or block, the ruling's words), written by a command and re-read by a hook on every tool call, so it takes effect without restart.

## Sources
- notes/items/gh-anthropics-claude-plugins-official.md: plugins/hookify core/config_loader.py and rule_engine.py; generated regexes are never tested against past commands

## History
- 2026-11-16 b44: created from the hookify plugin in Anthropic's official plugin directory; the ruling reaches the model at the matching action
