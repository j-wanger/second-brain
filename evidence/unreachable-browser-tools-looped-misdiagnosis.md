---
name: Browser tools that could never connect in cloud-runtime sessions left agents looping on a misdiagnosis
kind: finding
attached_to:
  - {to: prune-unsupported-tools-at-start, as: evidence+}
---
Registering local-browser extension tools in every session meant that, only in cloud-runtime sessions with no path to the user's browser, those tools always failed; agents looped on a misdiagnosis instead of falling back, so the tools were removed.

## Sources
- sources/repos/cyrusagents__cyrus.md: CHANGELOG; cloud-runtime sessions only, one reported issue, no rate given (the case to avoid)

## History
- 2026-11-23 b180: created from the Cyrus repo study (removal lens, note item 23): an observed cost of exposing tools the runtime cannot support
- 2026-11-23 f-b180: verifier b180: name and statement scoped to cloud-runtime sessions, where the source says the tools always failed; they had widened the failure to every session
