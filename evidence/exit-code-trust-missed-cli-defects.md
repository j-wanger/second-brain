---
name: Trusting the exit code missed most build defects; snapshot and diff caught all
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
On eight build defects and two controls, trusting the exit code caught 1/8 with 7 false greens; declaring the path, snapshotting, running and diffing caught 8/8 with no package; an adapter caught 6/8, then 8/8 after two fixes.

## Sources
- sources/repos/reticlehq__reticle.md: bench/cli-false-green/SCORECARD.md; no model in the loop; two arms changed after the first run; the corpus has not grown

## History
- 2026-11-18 b152: created from the Reticle repo study
