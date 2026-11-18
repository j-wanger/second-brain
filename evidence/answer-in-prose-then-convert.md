---
name: Answer in prose, then convert to the format in a second call
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Let the model answer in free prose, then convert the answer to the required structure in a separate second call; it scored about the same as free prose while still giving code a structured result.

## Sources
- notes/items/arxiv-org-abs-2408-02442.md: NL-to-Format, Section 2 and results
- notes/items/aider-chat-2024-09-26-architect-html.md: architect/editor mode: an architect call that cannot edit writes unambiguous, complete change instructions; a second editor call turns them into edit blocks
- sources/repos/appier-research__structure-gen.md: tasks/llm_parser.py prepends a per-task extraction prompt to the free-form response and asks a cheap model for the final answer

## History
- 2026-11-16 b32: created from "Let Me Speak Freely?"
- 2026-11-16 f-b48: Sources line from Aider's architect post (verifier b48, log 7214), moved from the dropped separate-solving-from-formatting
- 2026-11-17 b114: Sources line from the structure-gen repo
