---
name: Scan commit messages and identity fields, not only changed files
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Run a pre-publication content scanner over each commit's message and author and committer fields as well as changed files, since all of them go public on push.

## Sources
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: ChromiumOS checks each changed file, then the commit message; extending it to author and committer fields is the note's proposal

## History
- 2026-11-16 b43: created from ChromiumOS repohooks' blocked-terms check
