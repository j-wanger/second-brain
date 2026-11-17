---
name: Self-rated severity on review findings informed no decision
kind: finding
attached_to:
  - {to: confidence-from-outcome-records, as: evidence+}
---
Across 205 review findings in six runs, the model's own severity label gave zero Critical and 80% Info, and the fixer declined none of the 64 findings it received, so the severity and confidence labels were removed.

## Sources
- sources/repos/VirtusLab__orca.md: ADR 0022 amendment; six runs of the tool's own flows, no model named

## History
- 2026-11-17 b108: created from the Orca repo
