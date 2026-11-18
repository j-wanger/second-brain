---
name: A silent context cap blinded one arm and faked a comparison
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A context truncation to the first 50000 characters, applied silently, cut the whole-file arm on 23 of 30 pilot instances and none of the compressed arms, producing a spurious compressed-beats-full result.

## Sources
- sources/repos/integrallis__act-context.md: experiments/resolve/README.md audit table; v1 pilot, fixed in v2 with real sizes logged

## History
- 2026-11-17 b132: created from the act-context repository
