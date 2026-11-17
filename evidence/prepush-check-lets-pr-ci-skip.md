---
name: A pre-push check on the exact tree lets pull request CI skip that commit
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Mark commits with a trailer; the pre-push hook refuses a marked tip unless the full check passes on that tree, and pull request CI then skips it. The default branch ignores the trailer.

## Sources
- sources/repos/CapeOfGoodCode__prepush-ci.md: README.md and pre_push_hook.py; a local hook is skippable, so the repo also blocks --no-verify in a tool hook

## History
- 2026-11-17 b90: created from the prepush-ci repo
