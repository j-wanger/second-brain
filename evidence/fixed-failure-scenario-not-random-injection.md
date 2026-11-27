---
name: "Use fixed failure scenarios where luck could pass for recovery"
kind: technique
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: technique}
---
Fixed, deterministic failure scenarios can keep environment luck from passing for recovery-policy quality, since a vanishing transient failure can flatter retrying. Controlled random variation is also valid when conditions are accounted for.

## Sources
- sources/web/arxiv-2608-11977.md: Bench2Robust; failures are simulated rather than taken from real incidents; tool-use benchmark slices, not a product's own verification check

## History
- 2026-11-24 b189: created from the Bench2Robust paper, against plant-a-fault-to-run-the-recovery-path
- 2026-11-24 f-b189: verifier b189 (log 23603): statement restores the source's hedges ('can conflate', 'may make ... look robust') in place of flat claims
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/9 (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md; review/evaluation-9-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
