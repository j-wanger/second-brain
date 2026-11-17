---
name: A per-file compile cache ran slower than no cache under an on-access scanner
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
On Windows 11 with Defender, a warm npx took 535 ms with no cache, 554 ms with a per-file compile cache and 457 ms with one packed file; on a Dev Drive, 537, 520 and 454 ms.

## Sources
- notes/items/gh-nodejs-node-issues-66584.md: medians of 20 interleaved passes, one machine, a build without LTO; only the packed gap carries a 95% interval, the 19 ms loss has none

## History
- 2026-11-17 b78: created from Node issue 66584
