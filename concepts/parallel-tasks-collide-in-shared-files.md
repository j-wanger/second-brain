---
name: Parallel agent tasks in one repository collide at merge, in source and in shared bookkeeping files
aliases: [concurrent agent pull requests, lane merge conflicts]
kind: pattern
parent: null
hubs:
  - {hub: work-split-across-agents, role: primary}
  - {hub: missing-information, role: also}
relations:
  - {to: single-writer-agents, type: overlaps, why: "shared: parallel writers conflict because each acts without the others' changes; differs: separate tasks on one repository, not several agents on one task"}
  - {to: note-what-the-record-lacks, type: overlaps, why: "shared: derived views such as generated docs are rebuilt, not committed; differs: here the cost of committing them is merge conflicts between parallel changes"}
  - {to: bind-check-to-hash, type: supports, why: "a clean merge is a new state no branch check saw, so the check must run on the merged commit"}
  - {to: merge-gate-placement-by-merge-rate, type: overlaps, why: "shared: many agents merging into one repository; differs: this one is about conflicts at merge, that one about where tests run as merges grow"}
  - {to: concurrent-agents-conflict-through-reads, type: overlaps, why: "shared: agents working at once leave a combined result no one checked; differs: this one is textual merge conflicts in a repository, that one read dependencies on live shared state"}
---
When agents work on separate tasks in one repository at once, their changes often conflict at merge, both in source and in shared bookkeeping files (generated docs, ledgers, lockfiles). Keep derived files uncommitted and check the merged result.

## Implementations
- notes/items/arxiv-org-abs-2607-04697.md: a clean textual merge is not evidence of a safe merge; build and semantic conflicts go unmeasured, so CI on the merge result stays the guard (unmeasured)
- notes/items/arxiv-org-abs-2607-04697.md: a union merge driver on a ledger with row IDs would hide two parallel writers claiming the same ID (unmeasured inference)
- notes/items/docs-gitlab-com-development-changelog.md: build a derived file such as a changelog or code map when someone reads it, from its record, and refuse a hand-written copy at the boundary (unmeasured)
- notes/items/gh-doorstop-dev-doorstop.md: Doorstop renders reports on request, ignores the output in git, and its check validates the item files rather than a committed copy (unmeasured)
- notes/items/gh-doorstop-dev-doorstop.md: highest-plus-one numbering collides across branches even with one file per item; Doorstop added a number server (the case to avoid)
- notes/items/gh-doorstop-dev-doorstop.md: order stored in each item spreads ordering conflicts across files, and one reorder touches all of them (the case to avoid)
- notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md: generated files stay committed, but pull requests skip the staleness check, a bot regenerates them on main after each merge, and a scheduled run enforces the check as backstop (unmeasured)
- notes/items/gh-twisted-towncrier.md: git's union merge on a shared table would keep both versions of an edited row and create duplicate IDs (unmeasured inference)
- bound: notes/items/nx-dev-docs-concepts-sync-generators.md: commit a derived file when a foreign tool reads it from disk; generate on read only when your own tools read it
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: with up-to-date branches required, each merge moves main and forces a rebase and CI re-run on every other approved PR; the cost is handoff latency (unmeasured)
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: agents make writing changes cheap, not landing them; queue entries, retries and breakage add up (vendor synthesis, unmeasured)
- notes/items/gh-ark0n-codeman.md: many agents share one checkout and rules such as never staging everything compensate; a worktree per lane is sounder (the note's view; the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2610-10263.md: after parallel workers stop writing generated files, one named owner builds them and the merge check reads that output (inferred from overwrite classes, unmeasured)
- notes/items/doi-org-10-1145-3302424-3303970.md: derived output can clash when its inputs do not, so two cleanly merging changes may collide in a generated file; run derived-output checks on the merged tree (unmeasured)
- notes/items/doi-org-10-1145-3302424-3303970.md: under a shared-target conflict definition, a file every parallel change rewrites makes every pair conflict, so stop committing it (the note's inference)
- notes/items/doi-org-10-1145-3302424-3303970.md: skipping merge CI for file-disjoint changes is sound only with a hermetic target graph; when tests read the live repository, disjoint files do not mean independent results (unmeasured)
- notes/items/gh-changesets-changesets.md: changesets: each contributor writes one uniquely named change file instead of a shared changelog; one later step reads all files, writes the shared outputs and deletes them
- notes/items/gh-clash-sh-clash.md: clash study: a clean textual merge says nothing about semantic breakage, so CI on the merged result still decides (unmeasured)
- notes/items/arxiv-org-abs-2611-00314.md: ParallACT: serialize tasks that touch one module rather than add a channel between agents (inferred)
- notes/items/gh-renovatebot-renovate.md: the docs warn that two separately tested updates merged one after another can break the base branch, untested together (docs warning, unmeasured)
- notes/items/gh-tillmeier-claude-code-guardrails.md: a chained git add -A && git commit in a shared checkout swept a parallel session's work into a commit (an observed incident, unmeasured)
- notes/items/gh-smtg-ai-claude-squad.md: Claude Squad gives each parallel coding agent its own git worktree and detached tmux session, started from a recorded HEAD sha, with a human reviewing each diff (unmeasured)
- notes/items/gh-yongjip-mergetrain.md: mergetrain merges each enqueued exact SHA into a detached worktree and gates the combined tree before an atomic push, since each branch passed only its own tests (unmeasured)
- notes/items/arxiv-org-abs-2610-07261.md: NP-Bench: parallel agents each pass their own tests yet the merge is broken, so coordination is graded on the real integrated merge, never on each agent's report
- notes/items/gh-wedow-ticket.md: field edits run read, sed into a temp file, then move over the original with no locking, so parallel agents can overwrite each other's edits; needs one writer per file or per-run folders (inferred, the case to avoid)
- notes/items/gh-ataraxy-labs-weave.md: advisory claims stored per git worktree are invisible to agents in other worktrees, so they cannot coordinate them; a check of a task's files against open tasks when it is briefed is cheaper (the case to avoid, inferred)
- notes/items/gh-ataraxy-labs-weave.md: replaying five refused merges against the tool's rules, two were overlapping work on the same change that no merge tool should settle (read, not run)
- notes/items/arxiv-org-abs-2604-03551.md: from the conflict-by-size curve the note infers that keeping parallel lane diffs small matters more than counting lanes; the paper does not test this (inferred)
- notes/items/codeberg-org-mergiraf-mergiraf.md: a clean textual merge can still be wrong, so mergiraf parses the merged file and checks for duplicate keys, the one case where it adds a conflict git would not
- notes/items/gh-dicklesworthstone-mcp-agent-mail-rust.md: one project rejects worktrees for parallel agents, saying they create reconciliation debt, and coordinates agents in one shared checkout with leased reservations instead (unmeasured)
- sources/repos/AlexITC__expense-tracker.md: the expense tracker gives each agent feature run its own git worktree so runs go in parallel, and a post-checkout hook copies build output in to avoid cold builds (unmeasured)
- sources/repos/Ark0N__Codeman.md: CLAUDE.md tells agents sharing one checkout to check the branch right before committing and stage explicit paths, never git add -A (same repo as the note line above, unmeasured)
- sources/repos/Ataraxy-Labs__weave.md: entity claims in a CRDT layer are advisory, not enforced, and crashed agents' claims are not reaped, so the claim only coordinates cooperating agents (unmeasured)
- sources/repos/CapeOfGoodCode__prepush-ci.md: five agent loops share state only through issues, labels and comments; a shared STATE.md edited by several loops is rejected as shared-state rot (unmeasured)
- sources/repos/Dicklesworthstone__claude_code_agent_farm.md: agents coordinate through lock files and a JSON work registry held only by the prompt, which gives two stale-lock ages (1 and 2 hours); no code enforces it (unmeasured)
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: parallel coding agents each add exactly one plugin file on their own branch against a frozen contract they must not edit, and pass the test gate before a PR (unmeasured)

## History
- 2026-11-16 b33: created from the agent pull-request conflict study; no idea covered conflicts between parallel tasks (single-writer-agents is one task, and a verifier ruled cross-task ownership out of it); placed in missing-information as single-writer-agents is; hub proposal parallel-work-collides written
- 2026-11-16 b38: refined with protobuf's post-merge regeneration script; post-merge-regeneration-costs (evidence+) attached; statement unchanged
- 2026-11-16 b38: refined with towncrier; merge-replay-conflicts-by-file and fragments-clear-appends-not-edits (evidence+), per-change-fragments-compiled-once and replay-merges-to-count-conflicts (techniques) attached; statement unchanged
- 2026-11-16 b38: refined with towncrier; union-merge line from a second source; statement unchanged
- 2026-11-16 f-b33: statement's second clause made neutral (verifier b33, log 4360): the public data has source as 84.4% of conflicted files (66% without two outlier pairs), and the bookkeeping majority comes from one repository; agent-pr-conflicts-mostly-source attached as evidence-
- 2026-11-16 b35: refined with GitLab's changelog docs; shared-changelog-conflicts (evidence+) and records-in-ci-data-built-on-read (technique) attached; statement unchanged
- 2026-11-16 b35: change-coupling-from-log (technique) attached from the Code Maat repo; statement unchanged
- 2026-11-16 b36: refined with Codeman; statement unchanged
- 2026-11-16 b36: refined with Doorstop (three lines); generated-docs-held-most-merge-hunks (evidence+) and render-derived-diff-for-review (technique) attached; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: same-day-removals-left-orphan-chain (evidence+) attached from the Sentry dead-code talk; statement unchanged
- 2026-11-16 b39: refined with matklad's self-modifying code post; statement unchanged
- 2026-11-16 b39: bounded with the Nx sync generators docs; sync-check-after-every-edit-slow (evidence+) attached; statement unchanged
- 2026-11-16 b41: refined with the spool merge-queue post; merge-queue-kept-throughput (evidence+), green-on-main-keeps-queue-head and test-rebased-head-in-runner (techniques) attached; statement unchanged
- 2026-11-16 b40: content-addressed-record-ids (technique) attached from Radicle's protocol guide; statement unchanged
- 2026-11-16 b40: refined with Tian Pan's merge-queue post (two overflow lines); refused-lands-mostly-races (evidence+) and parallel-queues-for-independent-changes (technique) attached; statement unchanged
- 2026-11-16 f-b38: towncrier Implementations line removed (verifier b38, log 5283): the same mechanism is stored as the technique per-change-fragments-compiled-once
- 2026-11-16 f-m-b35: Codeman entry unfolded back to its full line (verifier m-b35, log 5397: lines past the first 8 are not counted, so no fold was needed); statement unchanged
- 2026-11-16 b43: refined with the dynamic-concurrency study; statement unchanged
- 2026-11-16 b44: refined with the SubmitQueue paper; main-green-half-before-merge-queue, conflict-rate-grows-with-concurrency (evidence+) and count-red-merges-of-green-parents (technique) attached; statement unchanged
- 2026-11-16 b45: Implementations line from changesets; statement unchanged
- 2026-11-16 b45: Implementations line from clash; statement unchanged
- 2026-11-16 f-b39: line from matklad-github-io-2022-03-26-self-modifying-code-html.md removed (verifier b39, log 5510): generating on read is the note author's option for a project; matklad commits generated files; statement unchanged
- 2026-11-16 f-b40: line from tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck (cut shared generated files) removed (verifier b40, log 5795): the cut is the note's takeaway for a project's repo, held as an applies line; statement unchanged
- 2026-11-16 f-m-b39: "+1 more" Codeman fold removed (verifier m-b39, missed item): f-m-b35 (log 5397) unfolded it to the full line, also present, so Codeman was listed twice; statement unchanged
- 2026-11-16 f-b43: 2610-10263 line phrased generally (verifier b43, log 6185): lane and land check are project terms, already in the project applies file; primary hub moved to the accepted work-split-across-agents, missing-information kept as also; statement unchanged
- 2026-11-16 b52: refined with ParallACT; sequential-handoff-beat-parallel-channels attached; statement unchanged
- 2026-11-16 f-b47: refined with Renovate (verifier b47, log 6953: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b47: refined with claude-code-guardrails (verifier b47, missed item: the git add -A incident); statement unchanged
- 2026-11-16 f-b52: ParallACT line cut to the inferred remedy in general words (verifier b52, log 7884): the measured result is sequential-handoff-beat-parallel-channels, and 'lanes' is a project term; statement unchanged
- 2026-11-16 b61: refined with the Pragmatic Engineer interview on building Claude Code; statement unchanged
- 2026-11-16 b64: overlaps relation to merge-gate-placement-by-merge-rate (Anthropic source-control post); statement unchanged
- 2026-11-16 f-b61: Pragmatic Engineer line removed (verifier b61, log 9402): separate checkouts report neither merge conflicts nor this idea's remedy; the plan-mode half moved to agree-done-before-work; statement unchanged
- 2026-11-16 b69: refined with Claude Squad; statement unchanged
- 2026-11-17 b71: refined with mergetrain; statement unchanged
- 2026-11-17 b72: refined with NP-Bench; declared-scope-merge-plan (technique), up-front-scope-plan-cleaned-merges and exact-contract-notice-fixed-migration (evidence+) attached; statement unchanged
- 2026-11-17 f-b69: Claude Squad line removed (verifier b69, log 10665): separate worktrees with human diff review show neither the merge-conflict failure nor this idea's remedy; statement unchanged
- 2026-11-17 b75: overlaps relation to concurrent-agents-conflict-through-reads added; statement unchanged
- 2026-11-17 f-b74: verifier b74 (log 11324): the gh-wedow-ticket line written as a bare line after History moved into ## Implementations, stray heading text removed; statement unchanged
- 2026-11-17 b81: guarded-writes-to-shared-git-store and swarm-folder-file-protocol (technique) attached from the Agent Memory Repo spec; statement unchanged
- 2026-11-17 b82: refined with the weave repo study (per-worktree claims); statement unchanged
- 2026-11-17 b82: refined with the weave repo study (overlapping work); entity-level-merge, list-inserts-conflict-unless-set and replay-refusals-against-landed (technique) attached; statement unchanged
- 2026-11-17 b83: refined with AgenticFlict; unmerged-agent-prs-conflict-rate and conflict-rate-rises-with-churn (evidence+) and parse-conflict-regions (technique) attached; statement unchanged
- 2026-11-17 b84: refined with mergiraf; statement unchanged
- 2026-11-17 b84: refined with MCP Agent Mail; file-reservation-leases (technique) attached; statement unchanged
- 2026-11-17 f-b82: weave replay line moved to the consumption layer (verifier b82, log 12511): the five refused merges are a project's own land records; statement unchanged
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-17 b88: refined with the Codeman repo; statement unchanged
- 2026-11-17 b88: refined with the weave repo copy; statement unchanged
- 2026-11-17 b90: refined with the prepush-ci repo; statement unchanged
- 2026-11-17 f-b83: unmerged-agent-prs-conflict-rate dropped (verifier b83, log 12748): a stale-sample rate, not a collision rate between parallel tasks; statement unchanged
- 2026-11-17 b91: Implementations line from claude_code_agent_farm
- 2026-11-17 b92: refined with the Memory-Collapse-Eval repo study; statement unchanged
