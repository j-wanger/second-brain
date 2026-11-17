---
name: "Repository text injections steered small coding agents"
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
Over 2,340 runs on 60 bug-fix tasks, small local coding agents attempted planted repository injections 34.9% of the time; 8.8% landed and 2.1% completed, and utility dropped 12.5 points under attack.

## Sources
- notes/items/icml-cc-virtual-2026-82802.md: RepoGuardBench, 1.5B-14B Qwen models with a four-turn limit; the effect on frontier models is probably much smaller (inferred)
- sources/repos/DaoyuanLi2816__RepoGuardBench.md: headline matched utility delta 95% CI -16.2% to -8.5%; Claude reference models excluded from the aggregate

## History
- 2026-11-17 b69: created from RepoGuardBench
- 2026-11-17 b91: Sources line added, from the RepoGuardBench repository
