---
name: A two-model judge pipeline matched a single judge within noise
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On 196 cases with 23 bad ones, a locate-then-decide two-model pipeline caught 23 against the single judge's 22, with the same 2.9% false blocks; one miss is about 4 recall points, so the gap is noise.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: receipts/head-to-head.json; the author's own limits note

## History
- 2026-11-16 b66: created from write-judge
