---
name: Call a saving measured only when a held-out arm shows it
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Report a saving as measured only from a holdout where whole conversations stay in one arm, which also keeps the prompt cache stable; otherwise label it an estimate against a learned baseline, with a confidence interval.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: headroom/proxy/output_savings.py; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
