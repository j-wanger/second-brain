---
name: A strong reasoning model scored higher returning whole files than diffs
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
o1-preview scored 79.7% on a code-editing benchmark returning whole files but 75.2% with search/replace diffs, and both o1 models had trouble conforming to simple text edit formats.

## Sources
- sources/repos/Aider-AI__aider.md: 2024-09-12 o1 post; marked as initial results; number of runs not stated

## History
- 2026-11-17 b87: created from the aider repo note
- 2026-11-17 f-b87: verifier b87 (log 13125): moved from answers-code-reads-go-through-typed-tools to tool-interface-is-context, beside unified-diff-cut-lazy-comments; both arms are text formats, so it says nothing for typed tool fields
