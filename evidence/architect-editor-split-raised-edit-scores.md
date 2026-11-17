---
name: Splitting reasoning from editing raised code-editing scores
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
On one code-editing benchmark, o1-preview scored 79.7% alone and 85.0% paired with an editor model; self-pairing raised Sonnet from 77.4 to 80.5, GPT-4o from 71.4 to 75.2 and GPT-4o-mini from 55.6 to 60.2.

## Sources
- notes/items/aider-chat-2024-09-26-architect-html.md: single runs, no variance; about 133 tasks (inferred), so 1 to 3 point gains may be noise; 2024 models on a format-heavy benchmark; agents editing through tool calls may lack the problem (inferred)
- sources/repos/Aider-AI__aider.md: repo study of the architect post: 85% with o1-preview architect and DeepSeek or o1-mini editor uses the slow whole-file format, probably not practical interactively; DeepSeek as editor helped all architects except Sonnet

## History
- 2026-11-16 b48: created from Aider's architect/editor post
- 2026-11-16 f-b48: moved to answers-code-reads-go-through-typed-tools (verifier b48, log 7214): separate-solving-from-formatting dropped as a rival node
- 2026-11-17 b87: refined with the aider repo note; statement unchanged
