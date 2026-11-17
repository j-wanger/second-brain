---
name: A delete's retry list missed the held-file error and its delay was off by 1000
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Since Node 23, fs.rmSync on Windows failed at once on a file another process held open, since permission_denied was not in its retry list, and a 5-second retryDelay waited about 5 ms.

## Sources
- notes/items/gh-nodejs-node-pull-64698.md: reported in issue 64016, fixed for Windows only; Node 22 and async fs.rm were never affected; read from source, POSIX sub-second delays round to no wait and the loop sleeps after its last attempt (not run)

## History
- 2026-11-17 b78: created from Node PR 64698
