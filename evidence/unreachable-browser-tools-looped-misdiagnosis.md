---
name: Browser tools that could never connect left agents looping on a misdiagnosis
kind: finding
attached_to:
  - {to: prune-unsupported-tools-at-start, as: evidence+}
---
Registering local-browser extension tools in every session, including cloud sessions with no path to the user's browser, made those tools always fail; agents looped on a misdiagnosis instead of falling back, so the tools were removed.

## Sources
- sources/repos/cyrusagents__cyrus.md: CHANGELOG; cloud-runtime sessions only, one reported issue, no rate given (the case to avoid)

## History
- 2026-11-23 b180: created from the Cyrus repo study (removal lens, note item 23): an observed cost of exposing tools the runtime cannot support
