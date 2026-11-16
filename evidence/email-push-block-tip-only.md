---
name: A server-side email push block reads only the tip commit's author
aliases: [private email push block]
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence-}
---
A server-side setting that blocks pushes exposing a private email reads only the tip commit's author against addresses registered as private. Older commits in the push, committer fields, names and unregistered guessed addresses all pass.

## Sources
- notes/items/docs-github-com-en-account-and-profile-how-tos-email-preferences-blocking-comman.md: read from the vendor docs, not tested directly; inferred that it would not have caught a guessed login-at-hostname address on one public repo

## History
- 2026-11-16 b9: created from the GitHub email push-block note
