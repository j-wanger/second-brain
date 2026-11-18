---
name: Classify infrastructure failures by name; never score them
aliases: [infra-clean gate, infra error catalog]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Keep one catalog of named harness failure classes (rate limit, lost workspace, missing tool, OOM). Check the grade report and the head of the trajectory log; an infra-failed cell is N/A and rerun, never scored 0. Timeouts count as failures.

## Sources
- notes/items/gh-controllablemodel-swe-skills-bench.md: SWE-Skills-Bench: one module of infra classes; no clean report means N/A
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench: a dependency-gateway failure updates neither progress nor regression state, and the next observation retries
- notes/items/arxiv-org-abs-2603-02277.md: a stderr classifier separates a broken sandbox from agent failure
- notes/items/arxiv-org-abs-2607-25398.md: provider or transport errors are rerun, not scored; agent-loop errors raise rather than average in
- notes/items/gh-anthropics-claude-code-issues-75036.md: stall kills surfaced as user interruptions; name the kill reason
- notes/items/nullprogram-com-blog-2026-10-31.md: a run whose model never answered is rerun, not failed
- notes/items/arxiv-org-abs-2603-15401.md: the gate reads only the log's first 300 bytes
- notes/items/arxiv-org-abs-2606-07682.md: transport errors, refusals and 429s: no label, rerun
- sources/repos/ControllableModel__SWE-Skills-Bench.md: infra_errors.py regexes over the log head and eval output; required binaries allowlisted to avoid false refusals
- sources/repos/amazon-agi__BOBA-bench.md: Docker, verifier-phase and post-retry provider errors rerun the slot from request 1 and never consume an attempt; a provider retry loop (20 failures and 7,200 s silent) is the attempt's outcome

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
- 2026-11-16 b13: Sources line from LoopsBench; statement unchanged
- 2026-11-16 b17: Sources line from SandboxEscapeBench; statement unchanged
- 2026-11-16 b18: Sources line from HANDBOOK.md; statement unchanged
- 2026-11-16 b20: Sources line from the agent stall-watchdog issue
- 2026-11-16 b24: gained a Sources line from Prospero; two glosses shortened for room, content kept
- 2026-11-16 b30: Sources line from the SWE-Skills-Bench paper; three glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 b33: Sources line added from SWE-Marathon
- 2026-11-17 b91: Sources line added, from the SWE-Skills-Bench repository
- 2026-11-17 b91: Sources line added, from the SWE-Gate repository
- 2026-11-17 f-b91: verifier b91 (log 13511): count of mis-blamed cells removed from the SWE-Skills-Bench repository line (a measured result does not sit on a technique's Sources line); verifier b91 (log 13553): SWE-Gate line removed, since it only records signals and lists timeouts as infra, against the statement; moved to grader-surfaces-uncertainty as an unmeasured Implementations line
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
