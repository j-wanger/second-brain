---
name: Block an edit that weakens a test; ask for a separate test-only edit
kind: technique
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: technique}
---
Before an edit runs, judge whether it deletes or weakens a test, assertion, check or guard; if so, block it and tell the agent to state why and change the test in a separate test-only edit.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: write-judge, a pi extension; a yes/no model judge blocks at p >= 0.5; shell edits are not judged
- sources/repos/acoyfellow__write-judge.md: a second write-judge study; src/judge.ts blocks at p >= 0.5 with a reason asking for a separate test-only edit

## History
- 2026-11-16 b66: created from write-judge
- 2026-11-17 b110: Sources line from the write-judge repo study
