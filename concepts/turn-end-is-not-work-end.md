---
name: A turn's end is not the end of the agent's work
aliases: [turn over not session over, pending wakeups]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: liveness-misjudged, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
  - {to: notify-owner-only-when-needed-or-ended, type: overlaps, why: "shared: a finished turn does not mean finished work, so 'done' waits for pending work; differs: that one picks which events reach the owner, this one keeps the session alive"}
---
An agent's turn can end while work it started is still pending, such as a scheduled wakeup or a background task. A runner that closes the session at turn end kills that work silently; check pending work before closing.

## Implementations
- sources/repos/daaain__claude-code-log.md: in one agent CLI a background sub-agent's spawn returns a stub at once, and its final answer arrives later as an injected notification message (documented from transcripts, unmeasured)
- sources/repos/jeduden__mdsmith.md: a PR-fixup skill waits on CI and review threads by re-invoking itself every minute through a scheduled loop, not a blocking shell loop, and cancels the loop once CI is green and no thread is open (unmeasured)
- sources/repos/pnpm__pnpm.md: the instruction file says a push does not end the task: wait for CI and the bots' new round, verify each finding, and repeat until checks are green and a round yields nothing (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
- 2026-11-17 b121: Implementations line from the claude-code-log repo study; statement unchanged
- 2026-11-17 f-b121: verifier b121 (log 16854): outcome is partial of notify-owner-only-when-needed-or-ended (reciprocal overlaps relation added there); Cyrus Implementations line removed, it repeats the technique hold-input-while-work-pending; statement unchanged
- 2026-11-17 b133: refined with the mdsmith repo study; statement unchanged
- 2026-11-18 b149: idle-stop-by-agent-work-state (technique) attached from the pi pod repo study; statement unchanged
- 2026-11-18 b149: refined with the pnpm repo study; statement unchanged
- 2026-11-18 b156: headless-team-run-left-orphaned-files (evidence+) attached from the Happy repo study; statement unchanged
- 2026-11-18 f-b135: primary hub moved to liveness-misjudged (verifier b135, log 18662, hub accepted); agent-changes-what-steers-it kept as also
