---
name: A separate call checks a saved note against the source it cites
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
After an agent saves a note, a separate model call reads the note and the source it cites and returns JSON with supported and a corrected note; an unsupported note is replaced by the correction.

## Sources
- sources/repos/PromtEngineer__context-rot-lab.md: lab.py note-validation fix for the poisoned-note scenario

## History
- 2026-11-17 b102: created from the context-rot-lab repo note
