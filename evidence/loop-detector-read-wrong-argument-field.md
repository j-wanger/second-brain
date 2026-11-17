---
name: A loop detector read tool arguments from the wrong field
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Read against the harness's types, a loop detector summarised tool arguments from a field the tool-call type does not use, so every call summary was likely just the tool name: path checks never match and any six same-name calls fire.

## Sources
- notes/items/gh-gmatht-pi-deadloop.md: summarizeArg reads block.input, pi's ToolCall stores arguments; inferred from reading, not run; the repo has no tests

## History
- 2026-11-17 b75: created from pi-deadloop
