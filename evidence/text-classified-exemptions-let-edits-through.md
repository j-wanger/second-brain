---
name: "Exemptions judged from edit text let code-changing edits through a gate"
kind: finding
attached_to:
  - {to: exemption-reads-real-state, as: evidence+}
---
In replayed security-review scenarios of edits that look like comments but change code, a gate's trivial and read-only exemptions let 20 of 21 must-deny steps through before fixes, and 0 after.

## Sources
- sources/repos/affaan-m__ECC.md: one synthetic scenario authored from security reviews of the same change; deterministic replay; labels are the author's

## History
- 2026-11-23 b177: created from ECC note item 21 (measurement lens)
