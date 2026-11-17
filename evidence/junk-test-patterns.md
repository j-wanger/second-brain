---
name: Flag tests that cannot catch a regression
aliases: [junk test patterns, vacuous assertions]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Flag self-comparisons, source greps, call-shape assertions, expected values computed by the code under test, mocks that supply the asserted behaviour, and negative controls that pass on the wrong guard.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: the test-audit skill's audit reference
- notes/items/docs-openclaw-ai-help-testing-writing-tests.md: the same list, linked from the test-writing page
- notes/items/gh-adamtornhill-code-maat.md: a test that keeps changing with the prose it pins checks wording, not behaviour; change coupling finds such tests (inferred)
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: the same junk-pattern list in the test-audit skill, as summarised in the ledger study
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD's verification-gap rubric names source-text assertions and mock-call checks, plus no-throw and snapshot-only checks
- notes/items/gh-obra-superpowers.md: Superpowers' test doctrine: every test names the break it catches, expected values are hand-derived literals, and change-detector tests and mirror assertions are bad

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 b11: Sources line from The Test Suite Was the Incident
- 2026-11-16 f-b11: The Test Suite Was the Incident Sources line removed (verifier b11: the source names a vacuous-test guard but none of the listed patterns); moved to obligations-before-prohibitions as an unmeasured Implementations line
- 2026-11-16 b35: Sources line added from OpenClaw's test-writing guide
- 2026-11-16 b35: Sources line added from the Code Maat repo
- 2026-11-16 b38: Sources line from the test-audit ledger
- 2026-11-16 b45: Sources line from BMAD-METHOD
- 2026-11-16 b57: Sources line from Superpowers
