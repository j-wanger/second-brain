---
name: The agent may propose a gate waiver, but only a human applies it
kind: technique
attached_to:
  - {to: self-granted-gate-exceptions-pile-up, as: technique}
---
Let the agent propose a waiver for a gate finding, apply waivers only by a human, and deny agent edits to the waiver file with a pre-tool hook.

## Sources
- notes/items/gh-keyboardsamurai-mutagate.md: mutagate PreToolUse denies writes to .mutagate/waivers.json (unmeasured)

## History
- 2026-11-16 b53: created from mutagate
- 2026-11-18 b135: Sources line from the mutagate repo study; statement unchanged
- 2026-11-18 f-b135: keyboardsamurai__mutagate line removed (verifier b135, log 18610): the b53 note line already cites mutagate's waiver hook
