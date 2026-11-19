---
name: A repo's documented context compression was switched off in code
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
Read in code, a reproduction-test agent whose README lists context compression has a summarizer set to trigger at 256000 tokens, but its graph nodes are commented out, so the shipped pipeline does not compress.

## Sources
- sources/repos/iSEngLab__ReProAgent.md: README, config.py, planner.py and generator.py

## History
- 2026-11-17 b131: created from the ReProAgent repo study
- 2026-11-18 f-b131: statement says the shipped pipeline does not compress, no longer that the shipped results ran without compression, which the source does not tie to the results (verifier b131, log 18201)
- 2026-11-19 b169: moved from check-the-scoring-instrument to check-a-setting-by-its-effect (consolidation): a documented setting with no effect in the shipped code
