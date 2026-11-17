---
name: Mutate the code once and confirm the kept test goes red
aliases: [deliberate mutation check]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For each restored contract, make one deliberate mutation of the production code it protects, confirm the keeper test fails, then restore the source byte for byte.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: the test-audit campaign's preservation review
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: the ledger's owner-fault proof, applied before removing a guarded test
- notes/items/gh-trailofbits-claude-code-config.md: an instruction-file line: verify tests catch failures by breaking the code and confirming the test fails (unmeasured)

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 f-b8: statement narrowed to restored contracts, as the note limits it (verifier b8)
- 2026-11-16 b38: Sources line from the test-audit ledger
- 2026-11-17 b73: Sources line from the Trail of Bits Claude Code config study
