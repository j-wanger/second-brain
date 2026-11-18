---
name: Any rule file, even random rules, beat no rules
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
On 58 discriminative SWE-bench Verified tasks, every rule-file condition beat the 50.0% no-rule baseline (56.9-63.8%); random rules equalled curated ones (63.8%), and shuffled or wrong-domain rules also helped.

## Sources
- notes/items/arxiv-org-abs-2604-11088.md: Exp. 1; no pairwise test significant, the claim rests on a sign test (p=0.008); Claude Code with Opus 4.6
- conflicts with: off-topic-text-hurts
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD's project-context theory doc cites an unnamed study in which random rules matched expert-curated ones (second-hand)

## History
- 2026-11-16 b58: created from "Guardrails Beat Guidance" (arXiv 2604.11088)
- 2026-11-16 b58: conflict line added: equal-length off-topic text lowered scores in a skill study
- 2026-11-17 b117: Sources line from the BMAD-METHOD repo study (second-hand)
