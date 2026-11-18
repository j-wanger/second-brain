---
name: Running code did not improve where a repair agent edited
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence-}
---
On issues solved both with and without execution, Claude Code's final edit hit the ground-truth file 97.4% of the time unrestricted and 98.3% when barred from running code, while making 5.0 edits and 8.8 test runs against 1.8 and 1.1.

## Sources
- sources/repos/mathieu0905__To_Run_Or_Not_To_Run.md: RQ3 report; 116 SWE-bench cases solved in both modes; the authors credit clear issue descriptions, untested

## History
- 2026-11-18 b139: created from the To Run or Not to Run artifact repo
