---
name: Fit isolation to the work
aliases: [worktree per agent, isolated checkout per agent]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: overlaps, why: "shared: several agents on separate tasks in one repository; differs: that one says their results still conflict at merge, this one fits isolation to the work, with separate copies where they help"}
  - {to: fan-out-only-for-separable-work, type: supports, why: "a separate copy and branch, where it fits, gives a part a clear owner"}
---
Fit isolation to the work: a separate working copy, holding only permitted, needed files, helps independent parallel changes be reviewed and merged alone; a reliably coordinated shared workspace can also serve, and neither isolates remaining shared state.

## Implementations
- sources/repos/electric-dragon-80000v__pi-cowboy.md: one agent per small subtask, each in a copy-on-write worktree on its own branch, on the claim that a long list of expectations invites drift (unmeasured)
- sources/repos/jonwiggins__optio.md: Optio's coding prompt tells each concurrent task to stay on its own branch and worktree, ignore other agents' branches, and stop after opening the PR because the orchestrator owns CI and review (unmeasured)
- sources/repos/kbwo__ccmanager.md: CCManager runs each agent session in its own git worktree, and a new worktree can copy the source worktree's conversation history (unmeasured)
- sources/repos/mattpocock__sandcastle.md: forking a primed session isolates only the conversation record; concurrent forks collided on second-granularity branch names and raced the host's git index, so each needs its own branch (unmeasured)
- sources/repos/mem0ai__mem0.md: a cheaper helper subagent works in its own git worktree and its changes stay there until the main agent reviews and copies them over (unmeasured)
- sources/repos/neul-labs__grite.md: agents sharing one .git directory must each use a separate data directory or actor id so the local database is not shared between processes (unmeasured)
- sources/repos/pi-pod__pipod.md: the agent is told to co-locate subagents on one checkout and use a separate sandbox only for its own image, egress or resources, leaving shared-writer discipline to the agent (the opposite default, unmeasured)

## History
- 2026-11-17 b122: created from the pi-cowboy repo note, with the pi repo note's shared-checkout rule as the case to avoid
- 2026-11-17 f-b122: verifier b122 (logs 16997, 17015): outcome is partial of parallel-tasks-collide-in-shared-files (reciprocal overlaps relation added there); pi shared-checkout line moved there as the case to avoid; statement unchanged
- 2026-11-17 b132: refined with the TEBench repository; statement unchanged
- 2026-11-17 b134: refined with the Optio repo study; statement unchanged
- 2026-11-17 b134: refined with the CCManager repo study; statement unchanged
- 2026-11-18 f-b132: iSEngLab__TEBench line removed (verifier b132, log 18207): the candidate checked shows this exact design is held as a flaw, yet it was added as a plain instance of a work-split idea
- 2026-11-18 b140: Implementations line from the Mem0 repo study; statement unchanged
- 2026-11-18 b143: refined with the grite repo study; statement unchanged
- 2026-11-18 b149: refined with the pi pod repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/8 (sources/owner/2026-11-26-walkthrough-harness-engineering-8-concurrent-work.md); reviewer-accepted wording (review/harness-engineering-8-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to parallel-tasks-collide-in-shared-files); relation why (to fan-out-only-for-separable-work)
