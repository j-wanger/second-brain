---
name: Test writers skip the task's unstated invariants
aliases: [latent constraints, implicit rules in test plans]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: score-each-demand, type: overlaps, why: "shared: requirements silently drop out of what is checked; differs: that one scores stated demands, this one concerns rules the task never states"}
status: dropped
demoted_to: test-unstated-invariants
---
Agents writing a test plan from a task rarely list its unstated invariants, such as a room never being double-booked, yet these give the clearest signal once listed. A test plan names them as their own category.

## Implementations
- notes/items/arxiv-org-abs-2603-25226.md: WebTestBench's gold checklists carry a Constraint category for latent logical rules beside functionality, interaction and content

## History
- 2026-11-16 b55: created from the WebTestBench paper note; no idea covered unstated invariants dropping out of agent-written tests
- 2026-11-17 b125: refined with the WebTestBench repo study; statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17409): WebTestBench repo line removed; the paper line already records latent-constraint checklist items; statement unchanged
- 2026-11-18 c: demoted to technique test-unstated-invariants on surface-unstated-cases-before-done: Naming 'unstated invariants' as their own category in a test plan is a specific way to 'list the inputs and cases a task leaves unstated' from surface-unstated-cases-before-done.
