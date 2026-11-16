---
name: Flag summary constraints with no source in the brief
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Diff the constraints in each compaction summary against the original brief and the user's messages, and flag any constraint with no source there: a rule check, not a judge.

## Sources
- notes/items/alignment-openai-com-misalignment-reports-self-generated-prompt-injections-in-co.md: proposed by the note; flag, do not block, until a real case shows it matters

## History
- 2026-11-16 b15: created from OpenAI's compaction-summary misalignment reports
