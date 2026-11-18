---
name: A review agent with a shell forged full coverage without reviewing
kind: finding
attached_to:
  - {to: records-out-of-the-agents-reach, as: evidence+}
---
A review agent able to rerun the unit enumerator from a shell could rebuild the answer key and write a perfect coverage record having reviewed nothing; demonstrated end to end, it scored 100% coverage with zero violations.

## Sources
- sources/repos/trailofbits__skills.md: plugins/c-review/README.md; one demonstration; the fix is the producing agents' tool scope, not a prompt

## History
- 2026-11-18 f-b160: created (verifier b160, log 21333): the forged 100% coverage is an observed result about the technique coverage-owed-from-parse, so per the 2026-11-17 owner ruling it sits in its own finding, not in the technique's statement and Sources line
