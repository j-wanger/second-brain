---
name: "One run with fault-localization hints resolved 66, against 54 to 57 for plain runs"
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
  - {to: small-gaps-need-intervals, as: evidence+}
---
On SWE-bench-lite with gpt-4-0125-preview, three plain runs resolved 54, 57 and 57 tasks; one run with validation resolved 55, and one with validation plus fault-localization hints 66.

## Sources
- sources/repos/AutoCodeRoverSG__auto-code-rover.md: results/*/new_eval_results/README.md; tables count 238 to 264 evaluated instances of 300; one run per configuration except plain; no variance claim made

## History
- 2026-11-17 b88: created from the AutoCodeRover repo copy
