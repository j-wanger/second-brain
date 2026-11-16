---
name: Bind a frozen harness to hashes of its code and contract
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Hash the runtime source files, evaluator source and task-contract tree, bind the frozen harness to those bytes, and keep the optimizer out of its runtime imports.

## Sources
- notes/items/arxiv-org-abs-2610-21244.md: frozen.py
- notes/items/gh-simple-agent-lab-rsihub.md: an evaluation contract hash read from the gen/0 tag only (evaluator tree, config, split manifest, dataset digests, runtime, model, retries, seeds, concurrency), so a candidate editing its evaluator copy cannot change its scoring
- notes/items/gh-tencent-skillhone.md: SkillHone pins the eval repo commit and the sha256 of each split file at campaign start and aborts if any changed; the evaluator runs outside the optimizer

## History
- 2026-11-16 b18: created from System1-Arena
- 2026-11-16 b24: gained a Sources line from SkillHone
- 2026-11-16 b23: Sources line from RSIHub; statement unchanged
- 2026-11-16 m-b27: repaired merge damage from parallel lanes; duplicated Sources and History blocks joined into one item, every lane's lines kept; statement unchanged
