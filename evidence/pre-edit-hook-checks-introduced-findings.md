---
name: Check an edit before it lands, counting only what it introduces
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Before an edit tool runs, rebuild the file as the tool would write it and run the rules on its change since the session baseline, with the session's other files as context; deny it only for findings the edit introduces.

## Sources
- sources/repos/tranhuuhuy297__narc.md: internal/hook/hook.go; also denied when it would leave the checker's config unparseable (unmeasured)

## History
- 2026-11-18 b160: created from the narc repo study
