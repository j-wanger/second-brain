---
status: dropped
dropped_why: "verifier b90, log 13375: a pre-push hook in the agent's session is the skippable check guard-the-boundary-out-of-reach contrasts with; the existing case-to-avoid entry for this repo there stands"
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
- 2026-11-17 f-b90: dropped (verifier b90, log 13375): not a way to carry out guard-the-boundary-out-of-reach; that idea already lists this repo's skippable trailer as the case to avoid
