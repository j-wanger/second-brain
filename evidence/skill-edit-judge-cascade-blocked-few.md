---
name: A judge cascade detected skill-edit regressions but blocked few
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On 35 synthetic labeled skill edits, a three-tier model judge cascade detected 20 of 25 regressions but blocked only 9 of 25, holding 7 of 8 cosmetic edits for review; single-tier judges falsely blocked 6 to 8 of 8.

## Sources
- notes/items/gh-lloydjf-ratchet.md: README numbers, not re-run; tasks and regressions are model-generated and not labelled by humans
- sources/repos/lloydjf__ratchet.md: repo study, README pilot sweep of 2026-10-16, cache off; the cascade cost $0.0384 per verdict against $0.0910 for the strongest judge alone (on 12 edits)
- sources/repos/lloydjf__ratchet.md: report table; the cascade's false-warn rate on cosmetic edits was 0.88 (7/8), while each single judge warned on none, blocking them instead

## History
- 2026-11-17 b68: created from Ratchet
- 2026-11-18 b138: Sources line from the Ratchet repo study; statement unchanged
- 2026-11-23 b177: Sources line from the Ratchet report table (measurement lens); statement unchanged
