---
name: A defense's lower mean risk hid no gain at the strongest prompt level
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
On an escalation eval, a defense harness averaged 21% risky against base models' 44%, 37% and 58%, but stayed flat (14-31%) across prompt levels; at the strongest level it scored 22.2% against 19.4%, no advantage.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: 36 samples per level (72 at the top), 12 scenarios; the top-level gap is inside overlapping intervals

## History
- 2026-11-18 b135: created from the ClayBuddy repo study; the average hid where the defense did not help
