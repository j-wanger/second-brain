---
name: A self-owned tool loop jails paths, caps results and returns errors
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
In a self-owned tool loop, resolve every path argument inside the repository lexically and by realpath, cut every tool result to 16 KiB with an explicit marker, and return tool errors as results so the model can self-correct.

## Sources
- sources/repos/navels__neal.md: providers/openai-compatible-tools.ts; the code notes path jailing does not sandbox the shell tool; unmeasured

## History
- 2026-11-18 b143: created from the neal repo study
