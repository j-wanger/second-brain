---
name: Hold children in a kill-on-close job only the parent can close
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
On Windows, assign each child to a kill-on-close job object whose handle only the parent holds, so the kernel ends the children when the parent exits. A child launched detached is not assigned and forfeits this.

## Sources
- notes/items/gh-libuv-libuv-blob-v1-x-src-win-process-c.md: libuv src/win/process.c lines 65-121 and 1117-1167; direct children only; the detached clause is the note's inference, needing one Windows run
- notes/items/gh-microsoft-playwright-blob-main-tests-config-commonfixtures-ts.md: neither Playwright's taskkill /T nor a lean tree-kill helper reaches Windows orphans whose parent died before the kill ran; the note says only a Job Object fixes that class (inferred)

## History
- 2026-11-17 b82: created from the libuv Windows process study
- 2026-11-17 b83: Sources line added from the Playwright child-process fixture study
