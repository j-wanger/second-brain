---
name: A two-model judge pipeline matched a single judge within noise
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On 196 cases with 23 bad ones, a single judge caught 23 against a locate-then-decide two-model pipeline's 22, with the same 2.9% false blocks; one miss is about 4 recall points, so the gap is noise.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: receipts/head-to-head.json; the author's own limits note
- sources/repos/acoyfellow__write-judge.md: receipts/head-to-head.json, 3 runs; the single judge's mean recall was 1 against the pipeline's 0.957, and the pipeline hypothesis was marked disproven

## History
- 2026-11-16 b66: created from write-judge
- 2026-11-17 b110: Sources line from the write-judge repo study; statement corrected, since the receipt shows the single judge caught 23 and the pipeline 22, not the reverse
