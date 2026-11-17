---
name: Short feedback for a repeated failure, full detail for a new one
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a patch still fails the original test, reply only that it still does not fix it; when a different test fails, send that test's name, line and error; on a compile error, send the compiler line.

## Sources
- notes/items/arxiv-org-abs-2304-00385.md: Section 3.2; fixed feedback strings in the reimplementation
- sources/repos/Aric3__an-implementation-of-chatrepair.md: a reimplementation on Defects4J with gpt-3.5-turbo; constants.py adds a fifth string for a 60 s test timeout (no aggregate numbers)

## History
- 2026-11-16 b49: created from ChatRepair
- sources/repos/Aric3__an-implementation-of-chatrepair.md: a reimplementation on Defects4J with gpt-3.5-turbo; constants.py adds a fifth string for a 60 s test timeout (no aggregate numbers)
- 2026-11-17 b88: Sources line from a ChatRepair reimplementation repo; statement unchanged
- 2026-11-17 f-b88: verifier b88: the ChatRepair reimplementation line copied from below History into ## Sources (the History copy stays, since History is append-only), and the stray bare 'Sources'/'History' lines deleted; statement unchanged
