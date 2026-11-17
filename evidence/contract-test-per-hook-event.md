---
name: One contract test per hook event
kind: technique
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: technique}
---
Give each hook event one contract test with the host's real payload: does the message reach the model, and does each field the hook reads exist.

## Sources
- notes/items/gh-anthropics-claude-plugins-official.md: the note's inference from hookify's defect list

## History
- 2026-11-16 b44: created from the hookify plugin in Anthropic's official plugin directory; tests the hook against the real shapes it consumes
