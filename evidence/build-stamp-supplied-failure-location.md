---
name: In one tool, failure locations came only from a build-time source stamp
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
With a build-time source stamp, 83 of 85 UI test failures carried a file and line (79 the exact file); with stamps stripped, 0 of 22 did, and 0 of 5 recoverable through any other route the tool offered.

## Sources
- sources/repos/reticlehq__reticle.md: bench/CONFIDENCE.md; measured once, not re-run; one fixture app the authors call well-named

## History
- 2026-11-23 b179: created from Reticle note item 45 (measurement lens)
- 2026-11-23 f-b179: verifier b179: restored the one-tool scope in name and statement
