---
name: The agent may propose a gate waiver, but only a human applies it
kind: technique
attached_to:
  - {to: self-granted-gate-exceptions-pile-up, as: technique}
---
Let the agent propose a waiver for a gate finding, apply waivers only by a human, and deny agent edits to the waiver file with a pre-tool hook.

## Sources
- notes/items/gh-keyboardsamurai-mutagate.md: mutagate PreToolUse denies writes to .mutagate/waivers.json (unmeasured)
- sources/repos/keyboardsamurai__mutagate.md: the pre-tool hook asks or denies edits to the waiver file, and since file-edit guards do not cover the CLI, its apply flag is refused when the session id came from a harness

## History
- 2026-11-16 b53: created from mutagate
- 2026-11-18 b135: Sources line from the mutagate repo study; statement unchanged
