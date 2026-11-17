---
name: Solve in one call, format in another
status: dropped
aliases: [architect and editor, plan-then-edit split, reason then format]
kind: pattern
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: answers-code-reads-go-through-typed-tools, type: overlaps, why: "shared: a strict output format is a cost on the model; differs: that one picks typed tool calls for answers code reads, this one moves the format work to a second call so the first can reason freely"}
  - {to: single-writer-agents, type: supports, why: "the solving call writes nothing; only the formatting call changes the work"}
---
One call that must both solve a task and obey a strict output format splits its attention between them. Let one call reason with no format to obey, and a second turn its answer into the required format or edits.

## Implementations
- notes/items/aider-chat-2024-09-26-architect-html.md: the architect call cannot edit and is told its instructions must be unambiguous and complete, showing only the changes; a second editor call turns them into edit blocks

## History
- 2026-11-16 b48: created from Aider's architect/editor post; overlaps answers-code-reads-go-through-typed-tools, which holds the format-cost evidence for answers code reads but not the split itself
- 2026-11-16 b51: view-edit-helpers-cut-cost-raised-resolve and edit-helper-cut-format-errors (evidence+) attached from SWE-Edit; statement unchanged
- 2026-11-16 f-b48: dropped as a rival node (verifier b48, log 7214): answer-in-prose-then-convert already held the split; Aider line moved there as a Sources line; architect-editor-split-raised-edit-scores and editor-sees-only-plan-and-files moved to answers-code-reads-go-through-typed-tools
- 2026-11-16 m-b51: b51 lane evidence (attached after the f-b48 drop) moved to answers-code-reads-go-through-typed-tools
