---
id: harness-engineering/8
theme: harness-engineering
question: How do agents running at once on separate tasks avoid conflicting?
principle: Run concurrent agents in separate working copies, capped at the scarcest shared resource, with a shared view of each other's actual work and a check of the merged result.
check: 'Launch agents on separate tasks up to the cap and one more, then merge their results. PASS: each has its own working copy, the launcher refuses the extra one at a stated cap, derived files only the project''s own tools read are untracked and each committed derived file a foreign tool reads has one regenerating owner, agents can read a shared task list or remote, claims expire after a set time, and the merged result runs the checks. PARTIAL: separate working copies and a checked merge, but one or more of the rest is missing (no cap, claims never expire, a tool-only derived file tracked or a committed one edited by each agent, no shared view). GAP: agents share a working copy or merges go unchecked. Noted, not scored: whether the cap is stated in the scarcest resource (inferred from a human-team case, not measured on agents).'
status: proposed
ideas:
- agent-per-working-copy
- parallel-tasks-collide-in-shared-files
- concurrent-agents-conflict-through-reads
- coordinate-for-agent-death
- cap-parallel-agents-at-the-constraint
- shared-work-view-carries-coordination
- shared-roster-lets-agents-pick-roles
loose:
- discount-restated-contributions
- hacks-spread-between-agents
from:
- harness-engineering/10
audit: passes
---
**Default:** Run concurrent agents in separate working copies, capped at the scarcest shared resource (reviewer, CI runners, CPU), with a shared view of each other's actual work and a check of the merged result. Keep derived files that only your own tools read (generated docs, rendered reports, code maps) uncommitted and rebuild them on read. Commit a derived file a foreign tool reads from disk, such as a dependency lockfile a package manager installs from, and coordinate its updates: one owner regenerates it after merge rather than each agent editing it. Hold claims as expiring leases so a vanished agent blocks no one.
**Why:** Concurrent agent pull requests often conflict, in source and in shared bookkeeping files, and messages alone did not carry coordination. Committing a derived file every parallel change rewrites makes those changes conflict, but the idea bounds the rule: commit a derived file when a foreign tool reads it from disk, and one project keeps generated files committed with a bot regenerating them on main after each merge (unmeasured). A cap at the shared constraint helps through queueing there (inferred from a human-team case, not measured on agents).
**Changes when:** Agents act on one live shared system: working copies and clean merges catch only textual conflicts, so coordinate writers on what each read; read-only agents need none. Showing an agent another's prior edits doubled overwrites of them, so test what the shared view exposes before widening it.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: derived files: only tool-only generated views stay uncommitted; reproducibility artifacts a foreign tool reads (lockfiles) stay committed with one regenerating owner, per the idea's own bound; check scores the resource-tied cap as noted, not required
