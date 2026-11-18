---
name: "Show long command output as head and tail with the elided count"
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Show command output under 10000 characters in full; for longer output show the first 5000 and last 5000 characters with the number of characters elided and a warning that the output was too long.

## Sources
- sources/repos/scaleapi__SWE-Atlas.md: SWE Atlas run_config/mswea/qa.yaml (mini-swe-agent scaffold); unmeasured
- sources/repos/scaleapi__SWE-bench_Pro-os.md: mini_toolcall.yaml observation template with the same 10000, 5000 and 5000 character split; unmeasured

## History
- 2026-11-18 b154: created from the SWE Atlas repo study
- 2026-11-18 b154: Sources line from the SWE-bench Pro repo study; statement unchanged
