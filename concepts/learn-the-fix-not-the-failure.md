---
name: Mine past sessions for the fix that followed a failure, and write it into the instructions
aliases: [offline failure learning, failure-then-fix pairs]
kind: process
parent: null
io: {input: "past agent session logs", operation: "find each failed action and the action that then succeeded, and turn the pair into a correction", output: "correction lines in the agent's instruction file"}
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: induce-routines-from-successes, type: overlaps, why: "shared: lessons are distilled from past runs; differs: this one pairs each failure with the fix that followed it, not whole successful runs"}
  - {to: lesson-states-the-class-not-the-case, type: overlaps, why: "shared: a correction becomes a written rule; differs: this one mines the correction from logs instead of taking it from a user"}
status: dropped
demoted_to: learn-the-fix-not-the-failure
---
Mine past agent sessions for a failed action followed by the action that fixed it, rather than cataloging failures, and write the fixes into the agent's instruction file so the next session starts with them.

## Implementations
- sources/repos/headroomlabs-ai__headroom.md: Headroom's learn step writes corrections (paths, runtimes, commands) into a marker-delimited section of the instruction file, replaced on each run (unmeasured)
- sources/repos/manaflow-ai__cmux.md: merged PRs are mined for review comments followed by a fix commit and a resolved or outdated thread; topic clusters become a checklist agents read before opening or merging a PR (unmeasured)
- sources/repos/nanocoai__nanoclaw.md: a learn skill rereads the commands, gotchas and decisions of a conversation, keeps the gotchas as the most valuable part, and refines an existing skill in place without near-duplicates (unmeasured)
- sources/repos/opendev-to__opendev.md: a scheduled security-audit agent keeps a journal in the repository, one entry per fix with Vulnerability, Learning and Prevention fields, for later passes to reuse (unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, log 17994): the log's store_gap said no idea covers turning mined session fixes into instruction-file lines, so the outcome is new; mine-failure-then-fix-pairs and weight-loops-over-one-off-failures moved here from error-analysis-before-evaluators
- 2026-11-18 b143: refined with the nanoclaw repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenDev repo study; statement unchanged
- 2026-11-18 b153: Implementations line from the rtk repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20417): a second study of one repository is not a second source (verifier precedent, f-b144); rtk's fail-then-succeed mining into rules is already held from notes/items/gh-rtk-ai-rtk.md (on induce-routines-from-successes); if this idea is its better home, move that entry with its own log line rather than add a second rtk entry; rtk-ai__rtk line removed; statement unchanged
- 2026-11-18 c: demoted to technique learn-the-fix-not-the-failure on induce-routines-from-successes: Mining "a failed action followed by the action that fixed it" and writing it "into the agent's instruction file" is a specific way to carry out induce-routines-from-successes's "organize successful runs into a few reusable lessons ... for later tasks".
