---
name: Rename-aside failed under open handles until a short retry
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
On Windows, renaming a folder aside failed with EPERM in 15 of 40 rounds while another process held a handle; the in-place fallback then threw ENOTEMPTY 10 of 15 times; a short rename retry gave 60 of 60 passes.

## Sources
- notes/items/gh-microsoft-vscode-blob-main-src-vs-base-node-pfs-ts.md: Vitest issue 11901 on one machine, read beside VS Code's pfs.ts; the retry was 10 tries at 10 ms times the attempt, and the rename always succeeded on the second try
- notes/items/gh-vitest-dev-vitest-issues-11901.md: e2e cleanup failed 3 of 10 runs; retrying the rename only on lock codes (EPERM, EACCES, EBUSY) passed 10 of 10 and 60 of 60; one reporter, one machine, Node 24.16; the rename always succeeded on its second try; issue still open

## History
- 2026-11-17 b77: created from VS Code's pfs.rimraf note
- 2026-11-17 m-b75: Sources line from Vitest issue 11901, merged in from rename-retry-cleared-windows-cleanup-flake (b78, the same 40-round EPERM and 60-of-60 retry result)
- 2026-11-17 f-m-b75: verifier m-b75 (log 12087): Vitest Sources line regains the 3-of-10 and 10-of-10 numbers and the lock-code-gated retry the merge dropped
