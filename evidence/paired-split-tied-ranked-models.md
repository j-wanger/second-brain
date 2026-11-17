---
status: dropped
dropped_why: "verifier fix-b79, log 12624: with equal resolved rates on the same 500 instances, an even split of discordant instances follows by arithmetic and measures nothing; the paired-noise remark kept as an unmeasured line on small-gaps-need-intervals"
name: Two models with equal leaderboard scores split evenly on discordant instances
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Two models with equal resolved rates (75.8% each) split 28 to 28 on the instances where exactly one resolved.

## Sources
- notes/items/swebench-com-bash-only-html.md: from the board's per-instance data, the note author's extraction; the note's claim that many top gaps of one to three points are within paired noise is unmeasured

## History
- 2026-11-17 b78: created from the SWE-bench Bash Only board
- 2026-11-17 f-b78: statement corrected (verifier b78, log 11942): the two models had identical scores, so the paired count overturned no ranking; the paired-noise claim moved to Sources as unmeasured
- 2026-11-17 f-fix-b79: dropped (verifier fix-b79, log 12624: with equal resolved rates on the same 500 instances, an even split of discordant instances follows by arithmetic and measures nothing; the paired-noise remark kept as an unmeasured line on small-gaps-need-intervals)
