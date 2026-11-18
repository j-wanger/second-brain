---
name: Number the source lines so the model returns a line per edit
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Send source with "N: " prefixes on each line, ask the model to return a line number per edit without echoing the prefixes and to make single-line edits only, then apply each edit by replacing that line.

## Sources
- sources/repos/codeintegrity-ai__mutahunter.md: the mutation engine's prompt and line-replacement apply step (unmeasured)

## History
- 2026-11-17 b119: created from the Mutahunter repo
