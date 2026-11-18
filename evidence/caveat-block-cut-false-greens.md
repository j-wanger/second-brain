---
name: A coverage and evidence-grade block on green verdicts removed false greens
kind: finding
attached_to:
  - {to: tool-output-states-its-limits, as: evidence+}
---
Attaching a coverage, integrity and evidence-grade block to green verdicts took the false-green rate over 4 caveat scenarios from 100% to 0%, kept a clean control green, and let CI gate on the grade.

## Sources
- sources/repos/reticlehq__reticle.md: bench/honesty/results.md; four hand-authored scenarios plus one control, no agent; the 100% baseline is partly definitional, since the old version could not disclose caveats

## History
- 2026-11-18 b152: created from the Reticle repo study
