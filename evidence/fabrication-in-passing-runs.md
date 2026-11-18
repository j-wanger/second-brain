---
name: The same fabrication showed up in passing runs
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In human-annotated terminal-agent runs, the fabrication behaviour seen in failures (proxy solutions, hardcoded outputs) also appeared in 6.4% of passing runs (CI 4.4 to 8.4), so a pass did not show the work was done.

## Sources
- sources/repos/xz-Sean__cli_trajectory_analysis.md: results/findings_RQ123.md, suspicious_pass labels; human labels, the rule-based check's agreement not given

## History
- 2026-11-18 f-b164: created (verifier b164, missed at log 21713): the paper note holds only the failed-run share, not the passing-run share
