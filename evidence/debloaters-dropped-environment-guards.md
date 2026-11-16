---
name: "Debloaters dropped environment-only error handlers, locks and initialisation"
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Debloating tools passing their tests dropped environment-only error handlers, mutex calls and variable initialisation; one cut rm's skip of "." and "..", and testing that intermediate build deleted the container's /bin.

## Sources
- notes/items/arxiv-org-abs-2604-17717.md: seven failure classes (Table 3), four unseen by test-based studies; environment-dependent error paths are not a coverage problem more tests can fix

## History
- 2026-11-16 b33: created from the code-debloating ground-truth study
