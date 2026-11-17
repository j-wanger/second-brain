---
name: A test waits on the state the work produces, not on time
aliases: [condition waits, async-wait flakes, sleep-based tests]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: time-bound-measures-the-platform, type: overlaps, why: "shared: assert the event, not elapsed time; differs: there the timed window holds process launches, here any wait on asynchronous work"}
---
A test that waits on asynchronous work by sleeping or a fixed timeout fails when timing shifts, not when the code breaks. Wait on a condition the work produces; a lengthened sleep is the least reliable repair.

## Implementations
- notes/items/doi-org-10-1145-3476105.md: the flaky-test survey files async wait as an external flake cause and advises condition waits over longer bounds or more reruns (the advice; the cause shares are attached as a finding)
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: a 'speed up tests' commit removed a sleep and made tests flakier; a flake green on rerun can hide a real race (the case to avoid, inferred)

## History
- 2026-11-16 f-b35: created (verifier b35, log 4795): no idea covered tests that wait on time instead of the produced state; time-bound-measures-the-platform holds only process launches; async-wait-leads-flake-causes moved here
- 2026-11-16 b43: refined with Lam et al. 2020; flaky-root-causes-timing-and-shared-state attached; statement unchanged
- notes/items/doi-org-10-1145-3476105.md: the note author, reading the flaky-test survey, advises condition waits over longer bounds or more reruns (unmeasured; the survey's cause shares and repairs are attached as findings)

## History
- 2026-11-16 f-b35: created (verifier b35, log 4795): no idea covered tests that wait on time instead of the produced state; time-bound-measures-the-platform holds only process launches; async-wait-leads-flake-causes moved here
- 2026-11-16 f-fix-b39: sleep clause stated as the source does and the Implementations line attributed to the note author (verifier fix-b39, log 6033); flake-fixes-add-condition-waits (evidence+) attached
