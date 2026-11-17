---
name: Trust only snapshot paths under the hook's own temp prefix
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
A review hook reads a previous-version path named in agent-written text only if it lies under the hook's own temp-directory prefix, so the text cannot point the diff at arbitrary files.

## Sources
- notes/items/gh-umputun-revdiff.md: revdiff plan-review-hook.py, $TMPDIR prefix check

## History
- 2026-11-17 b75: created from revdiff
