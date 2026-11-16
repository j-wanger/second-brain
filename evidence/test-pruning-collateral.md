---
name: A large test prune lost coverage an independent review restored
aliases: [test pruning campaign]
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
  - {to: independent-verifier, as: evidence+}
---
One test-pruning campaign removed 48,278 test and support lines (40.7%). An independent review then found nine coverage gaps, which were restored, and three baseline failures turned out to be real delivery bugs.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: one campaign on one subsystem
- notes/items/docs-openclaw-ai-help-testing-writing-tests.md: the campaign file: independent reviewers hunted contracts that lost their only proof and found nine real gaps
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: the Telegram campaign: three real baseline bugs, nine gaps found by review

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 b38: Sources line from the test-audit ledger
- 2026-11-16 b35: Sources line added from OpenClaw's test-writing guide
- 2026-11-16 m-b35: History blocks from two lanes joined after the union merge
