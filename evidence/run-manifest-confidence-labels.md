---
name: Per-task run manifest with a confidence label per field
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Per task, record model, runtime, tool and skill, each labelled declared, inferred, verified or unresolved; verified fails closed unless a trusted source can establish it, and a diff reports confidence changes.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: agile-v-aibom/SKILL.md and contracts/semantics.py; regexes also reject captured reasoning and secrets in the manifest

## History
- 2026-11-17 b87: created from the Agile V skills repo note
