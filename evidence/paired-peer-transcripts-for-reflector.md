---
name: Show the reflector a failing and a succeeding agent on the same task
aliases: [cross-lineage reflection]
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Pick a peer that attempted the same task where not both solved it; show the reflector both run logs and patches side by side and ask for a transferable lesson, not a copied diff.

## Sources
- notes/items/arxiv-org-abs-2608-07645.md: Mendel Godel Machine strategy C, prompts/self_improvement_prompt.py; no code from two parents is merged
- sources/repos/RealLcz__MGM.md: hgm.py strategy C: the failing side is primary and its child joins the failing lineage; config weights strategies A, B, C at 0.1, 0.45, 0.45
- sources/repos/YanShuo1992__PCE.md: when the parent drew a failed instance another member solved, the second improvement slot goes to a member that solved it (unmeasured)

## History
- 2026-11-16 b26: created from the Mendel Godel Machine
- 2026-11-17 b103: Sources line from the MGM repo study
- 2026-11-17 b108: Sources line from the PCE repo
