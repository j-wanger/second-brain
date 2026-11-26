# Harness engineering/8: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-8-concurrent-work.md (owner answer "Agreed"), which replaced the mandatory separate working copies, the blanket generated-file rules and the mandatory expiring leases. These drafts only implement that answer, for actual conflicts only (the agent-per-working-copy wording follows the reviewer's correction): one signed replacement and six unsigned ones. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## parallel-tasks-collide-in-shared-files (signed; conflict: a blanket rule to keep derived files uncommitted)
- Current signed record: consumption/agreed.json, agreed 2026-11-17T00:18:58.604Z; also in every Atlas pull snapshot.
- Current statement: "When agents work on separate tasks in one repository at once, their changes often conflict at merge, both in source and in shared bookkeeping files (generated docs, ledgers, lockfiles). Keep derived files uncommitted and check the merged result."
- Draft wording (40 words): "When agents work on separate tasks in one repository at once, their changes often conflict at merge, in source and in shared bookkeeping files. Decide what generated files to commit by need, coordinate their updates, and check the combined result."
- Display name: "Parallel tasks collide at merge; coordinate shared files" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## agent-per-working-copy (no direct record, not yet covered by any agreed bundle; conflict: a working copy mandated for every parallel agent)
- Current statement: "Give each agent working in parallel a small subtask in its own working copy and branch, untracked files included, so each result can be reviewed and merged on its own. Copy-on-write clones keep such copies cheap."
- Draft wording (37 words): "Fit isolation to the work: a separate working copy, holding only permitted, needed files, helps independent parallel changes be reviewed and merged alone; a reliably coordinated shared workspace can also serve, and neither isolates remaining shared state."
- Display name: "Fit isolation to the work" (slug kept).
- Supporting text, not part of the statement: copy-on-write clones kept separate copies cheap in one repository on one platform (APFS); that is a bounded observation, not a general cost claim.
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## coordinate-for-agent-death (no direct record, not yet covered by any agreed bundle; conflict: mandatory expiring leases and no single coordinator)
- Current statement: "When agents coordinate, any of them can vanish mid-task through context overflow, a crash or a reset. Hold claims as leases that expire and can be reclaimed, and give no single agent a role whose loss stops the rest."
- Draft wording (36 words): "When agents coordinate, any can vanish or return late. Make ownership recoverable: expiring claims are one option, expiry does not prove a worker stopped, and where exclusivity matters a stale worker must not overwrite newer work."
- Display name: "Make ownership recoverable when an agent vanishes" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## cap-parallel-agents-at-the-constraint (no direct record, not yet covered by any agreed bundle; narrow conflict: the scarcest resource as a universal formula)
- Current statement: "Limiting agent lanes in flight can help through queueing at shared constraints, such as a reviewer, CI runners or CPU; set the cap from the scarcest one, not free slots (inferred from a human-team case)."
- Draft wording (37 words): "Limiting agent lanes in flight can help through queueing at shared constraints such as a reviewer, CI runners or CPU (inferred from a human-team case). Bound parallel work by what the whole workflow supports, adjusting at bottlenecks."
- Display name: "Bound parallel work by what the workflow supports" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## shared-work-view-carries-coordination (no direct record, not yet covered by any agreed bundle; conflict: messages alone said never to coordinate)
- Current statement: "When several agents write parts of one change, letting each see the others' actual work, such as a shared scratchpad, task list or git remote, can carry the coordination; messages alone do not, and can leave two agents below one."
- Draft wording (36 words): "When several agents write parts of one change, a usable current view of each other's work, such as a task list, shared artifacts or a git remote, can carry the coordination; timely messages may also suffice."
- Display name: "A current view of each other's work helps coordinate writers" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## shared-roster-lets-agents-pick-roles (no direct record, not yet covered by any agreed bundle; conflict: a mandatory consolidated roster file)
- Current statement: "Parallel agents can specialize without anyone assigning roles: each keeps its own role file, rewritten only when its work really shifts, and every agent reads a consolidated roster of all roles before planning."
- Draft wording (31 words): "Parallel agents can specialize without assigned roles when each can see what the others are responsible for, through a roster, task records or shared artifacts; no particular roster file is required."
- Display name: "Visible responsibilities let parallel agents pick roles" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## discount-restated-contributions (no direct record, not yet covered by any agreed bundle; narrow conflict: every restatement must earn less)
- Current statement: "Where many agents earn a shared reward for contributions, a contribution that restates the work it builds on must earn less, or agents are paid for repeating each other."
- Draft wording (33 words): "Where agents earn a shared reward for contributions, restating others' work should not count as new progress by itself, while a useful summary or synthesis can still earn credit for what it adds."
- Display name: "Restating others' work is not new progress by itself" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Unchanged
- concurrent-agents-conflict-through-reads (no direct record): compatible; it matches the decision's read-dependency and combined-result rules.
- hacks-spread-between-agents (direct record: read 2026-11-16T20:47:16.933Z): preserved as it stands, with its read record and source unchanged and no upgrade to agreed through any bundle. Its categorical propagation claim is not endorsed by this review; the decision's own bound is that shared work is information to check, not authority or proof.

## Closeout queue
- The reviewer accepted all seven drafts as faithful (review/codex-review/harness-engineering-8-audit-2026-11-26.md); all seven are queued for the theme closeout: parallel-tasks-collide-in-shared-files through an owner-accepted rewording proposal, export and pull (signed), and agent-per-working-copy, coordinate-for-agent-death, cap-parallel-agents-at-the-constraint, shared-work-view-carries-coordination, shared-roster-lets-agents-pick-roles and discount-restated-contributions through direct statement edits with History lines (unsigned), before final bundling. concurrent-agents-conflict-through-reads stays unchanged; hacks-spread-between-agents stays a direct read, neither endorsed nor upgraded. Nothing is applied now.
