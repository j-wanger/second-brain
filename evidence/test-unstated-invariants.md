---
name: "Test writers skip the task's unstated invariants"
kind: technique
attached_to:
  - {to: surface-unstated-cases-before-done, as: technique}
---
Agents writing a test plan from a task rarely list its unstated invariants, such as a room never being double-booked, yet these give the clearest signal once listed. A test plan names them as their own category.

## Sources
- notes/items/arxiv-org-abs-2603-25226.md: WebTestBench's gold checklists carry a Constraint category for latent logical rules beside functionality, interaction and content

## History
- 2026-11-18 c: demoted from idea test-unstated-invariants: Naming 'unstated invariants' as their own category in a test plan is a specific way to 'list the inputs and cases a task leaves unstated' from surface-unstated-cases-before-done.
