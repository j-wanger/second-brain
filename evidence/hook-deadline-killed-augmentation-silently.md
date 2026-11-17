---
name: A hook deadline silently killed context injection in every session
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A 300 ms hook deadline killed a context-augmentation hook on cold starts, so the augmentation appeared in 0 of 24 observed sessions; a hook that fails open looks the same as one with nothing to say.

## Sources
- notes/items/gh-deusdata-codebase-memory-mcp.md: a code comment in src/cli/hook_augment.c recording real sessions
- sources/repos/DeusData__codebase-memory-mcp.md: the default in-process budget became 2000 ms, env-configurable, with a timeout breadcrumb log since a fired deadline looked like no matches

## History
- 2026-11-17 b84: created from codebase-memory-mcp
- 2026-11-17 b91: Sources line added, from the codebase-memory-mcp repository
