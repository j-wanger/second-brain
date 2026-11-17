---
name: A child process holds a file lock and prints a ready line
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
To test a Windows file-lock failure deterministically, have a child process open the file with an exclusive share flag and print a ready line; the parent acts only after reading it, instead of relying on a timing race.

## Sources
- notes/items/gh-nodejs-node-pull-64698.md: Node's rmSync EPERM test opens the file with flag 0x10000000 (share mode 0), then prints "locked"

## History
- 2026-11-17 b78: created from Node PR 64698
