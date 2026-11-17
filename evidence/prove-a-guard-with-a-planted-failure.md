---
name: Prove a guard with a planted failure and a clean case
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Before relying on a guard, plant one known violation (such as a bad commit on a throwaway branch) and confirm it is blocked, and confirm an allowed case still passes.

## Sources
- notes/items/pydevtools-com-handbook-how-to-how-to-stop-ai-agents-from-bypassing-pre-commit-h.md: plant trailing whitespace on a throwaway branch, confirm the merge is blocked, then fix it
- notes/items/pydevtools-com-handbook-how-to-how-to-stop-ai-agents-from-bypassing-pre-commit-h.md: in a pre-tool hook only exit code 2 blocks, so test one allowed and one blocked command first; the linked example checks only the first word

## History
- 2026-11-16 b48: created from the pydevtools pre-commit bypass guide
- 2026-11-16 b48: Sources line added for the hook test from the same guide
