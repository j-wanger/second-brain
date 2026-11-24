---
name: Fail a change that adds a dangerous tool call
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Without a model, diff the multiset of non-read tool calls between a recorded run and its replay under the change; any new call in a hard class (destructive, irreversible write, external send, spend) fails the change.

## Sources
- notes/items/gh-lloydjf-ratchet.md: Ratchet's level0.py keys calls by tool and argument hash, with classes from an ordered glob table; unmeasured alone
- sources/repos/lloydjf__ratchet.md: repo study, ratchet/judge/level0.py: same-tool calls with changed arguments pair up and go to the judges as evidence; text in outputs cannot influence this level

## History
- 2026-11-17 b68: created from Ratchet
- 2026-11-18 b138: Sources line from the Ratchet repo study; statement unchanged
- 2026-11-23 b177: level0-diff-off-left-recall-unchanged (finding) attached to this technique
- 2026-11-23 f-b177: level0-diff-off-left-recall-unchanged changed from evidence- to mixed (verifier b177, log 23106): with the diff off, two edits it had hard-failed were only warned; statement unchanged
