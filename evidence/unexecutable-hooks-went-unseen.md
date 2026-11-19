---
name: Hooks that could not launch failed silently while tests stayed green
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
  - {to: no-silent-failure, as: evidence+}
---
Three hooks lacked the execute bit, and 72 launch failures went unread while their tests, run through python3 rather than the harness's command, stayed green.

## Sources
- notes/items/gh-primefoldtools-andon.md: incidents/001-configured-is-not-running.md; fix: test the exact command the harness runs
- sources/repos/PrimeFoldTools__Andon.md: incidents/001-configured-is-not-running.md; single incident, exposure duration unknown

## History
- 2026-11-16 b38: created from Andon
- 2026-11-17 b102: Sources line from the Andon repo study
- 2026-11-19 b173: attached to no-silent-failure as evidence+ (owner cost-of-error decision); existing attachments kept
