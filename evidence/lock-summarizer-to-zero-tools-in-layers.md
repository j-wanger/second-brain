---
name: Lock a summarizer that reads untrusted output to zero tools in several layers
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Give a model that reads untrusted tool output no tools through several independent layers: an empty tool list, empty auto-approve, a deny list, a denying permission callback, a working-directory jail and no inherited settings, so removing one layer reopens nothing.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/sdk/hardened-options.ts; before this, only a deny list kept the observer from tools a future SDK release might add (unmeasured)

## History
- 2026-11-18 b159: created from the claude-mem repo study
