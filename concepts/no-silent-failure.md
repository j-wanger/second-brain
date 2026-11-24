---
name: No failure may be silent
aliases: [silence is not success, loud failure, fail loudly]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: liveness-misjudged, role: also}
relations:
  - {to: stall-detector-outside-the-loop, type: supports, why: "generalizes it: a stall detector that did not run is one silent check; this rule covers every guard, check and step"}
  - {to: guard-fails-closed, type: supports, why: "generalizes it: a guard that cannot check must not pass silently; there the safe signal is to block"}
  - {to: grader-surfaces-uncertainty, type: supports, why: "generalizes it: a grader that cannot judge says so instead of forcing a verdict or falling back silently"}
  - {to: obligations-before-prohibitions, type: supports, why: "generalizes it: a system that does nothing, or a test that asserts nothing, passes silently unless the duty is checked"}
  - {to: check-the-scoring-instrument, type: supports, why: "generalizes it: scoring code that fails silently yet prints a plausible number is one case of a silent failure"}
  - {to: controls-follow-cost-level, type: bounds, why: "silence is not a cost level to rank against irreversibility; this rule holds at every level"}
---
No failure may be silent. Every guard, check, detector and long-running step must give a signal someone sees when it fails or does not run; silence is never taken as success.

## Implementations
- sources/owner/2026-11-19-cost-of-error-policy.md: owner decision: silent failure is not a level ranked against irreversibility but a defect to remove at every level; both irreversible and silent failures are governed (owner-signed policy)
- notes/items/gh-dagger-container-use.md: the commit skip list drops .env, build output, binaries and files over 10 MB without telling the agent (the case to avoid)

## History
- 2026-11-19 b173: created from the owner's cost-of-error decision record; generalizes four ideas that each cover one kind of silent failure
- 2026-11-19 f-b173: History correction: the b173 line's 'four ideas' should read five (stall-detector-outside-the-loop, guard-fails-closed, grader-surfaces-uncertainty, obligations-before-prohibitions, check-the-scoring-instrument) (verifier b173, log 22998)
- 2026-11-19 f-b173: dagger copy-out line kept here as its one outcome and removed from guard-fails-closed (verifier b173, log 23000)
- 2026-11-22 b176: agent-reports-its-own-failures demoted to technique agent-reports-its-own-failures, attached here (second-source pass: one source (Cyrus); no second system has an agent report its own failures, and no-silent-failure's claim covers this way of making a deployed agent's failure visible; both verifiers accepted)
- 2026-11-23 b180: background-sync-archived-under-it (evidence+) attached from OpenSpec (removal lens); statement unchanged
- 2026-11-23 b180: git-error-read-as-nothing-to-reverify (evidence+) attached from Reticle (removal lens); statement unchanged
