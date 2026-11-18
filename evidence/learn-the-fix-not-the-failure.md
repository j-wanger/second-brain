---
name: "Mine past sessions for the fix that followed a failure, and write it into the instructions"
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea learn-the-fix-not-the-failure, its lines kept verbatim"
---
Mine past agent sessions for a failed action followed by the action that fixed it, rather than cataloging failures, and write the fixes into the agent's instruction file so the next session starts with them.

## Sources

- sources/repos/headroomlabs-ai__headroom.md: Headroom's learn step writes corrections (paths, runtimes, commands) into a marker-delimited section of the instruction file, replaced on each run (unmeasured)
- sources/repos/opendev-to__opendev.md: a scheduled security-audit agent keeps a journal in the repository, one entry per fix with Vulnerability, Learning and Prevention fields, for later passes to reuse (unmeasured)
- sources/repos/nanocoai__nanoclaw.md: a learn skill rereads the commands, gotchas and decisions of a conversation, keeps the gotchas as the most valuable part, and refines an existing skill in place without near-duplicates (unmeasured)
- sources/repos/manaflow-ai__cmux.md: merged PRs are mined for review comments followed by a fix commit and a resolved or outdated thread; topic clusters become a checklist agents read before opening or merging a PR (unmeasured)
## History
- 2026-11-18 c: demoted from idea learn-the-fix-not-the-failure: Mining "a failed action followed by the action that fixed it" and writing it "into the agent's instruction file" is a specific way to carry out induce-routines-from-successes's "organize successful runs into a few reusable lessons ... for later tasks".
