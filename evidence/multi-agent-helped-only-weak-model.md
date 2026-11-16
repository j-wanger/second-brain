---
name: On a coding benchmark, multi-agent helped only the weak model
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
On 20 SWE-bench Verified tasks, strong models scored at or above every multi-agent variant alone (75 vs 70; 70 vs 55); only a weak model gained (5 vs 35). Mixed-strength teams did not beat a strong model alone.

## Sources
- notes/items/arxiv-org-abs-2512-08296.md: Appendix F Table 16, intervals about plus or minus 20 points so single cells prove little; Table 12, a weak orchestrator or weak workers lost 1 to 20 points

## History
- 2026-11-16 b13: created from Towards a Science of Scaling Agent Systems
