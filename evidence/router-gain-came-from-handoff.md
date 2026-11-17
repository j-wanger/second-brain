---
name: A routed system's gain came from the handoff, not the router
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
On 266 tasks a scout-routed system solved 159 at $0.230 per solve; the cheapest fixer plus the scout's handoff, with no router, also solved 159 at $0.227. The router sent 263 of 266 tasks to that fixer.

## Sources
- notes/items/arxiv-org-abs-2608-04804.md: Scrouting Table IV, SWE-bench Pro Python; the strong fixer alone solved 158 at $1.274 and the cheap one alone 149; a one-task margin; cost counted all-in for the system, API-only for solo runs
- sources/repos/TransformerOptimus__superscout.md: repo of the same paper; the no-router ablation sends every task to the cheapest fixer with the handoff, and the calibrated router put 263 of 266 there

## History
- 2026-11-16 b51: created from Scrouting
- 2026-11-17 b107: Sources line from the SuperScout repo (paper already stored)
