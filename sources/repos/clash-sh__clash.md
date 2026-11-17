---
repo: clash-sh__clash
url: https://github.com/clash-sh/clash
commit: 2ac931c50d2bea96ad63e517ba603fab2a433a33
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, plugins/clash/hooks/hooks.json, src/check.rs, src/worktree/conflict.rs]
---
Clash is a Rust CLI that predicts merge conflicts between git worktrees, aimed at people running several coding agents in parallel, one per worktree; it plugs into Claude Code as a pre-write hook.

## Items

### 1. technique: Coordinate parallel agents through a pre-write hook: on every Write/Edit/MultiEdit, the target file is checked against all other worktrees, and on conflict the hook returns permission "ask" with the reason also injected as additional context.
file: `plugins/clash/hooks/hooks.json`
> "PreToolUse": [
>       {
>         "hooks": [
>           {
>             "type": "command",
>             "command": "clash check"
>           }
>         ],
>         "matcher": "Write|Edit|MultiEdit"
file: `src/check.rs`
> let hook_output = HookOutput {
>                 hook_specific_output: HookDecision {
>                     hook_event_name: "PreToolUse",
>                     permission_decision: "ask",
>                     permission_decision_reason: reason.clone(),
>                     additional_context: Some(reason),
>                 },
>             };

### 2. technique: Conflict prediction combines an in-memory three-way merge of each worktree pair's committed HEADs (repository never modified) with a per-file check of uncommitted on-disk changes in the other worktrees; the merge simulation itself sees only committed work, despite the README's "during development" framing.
file: `src/worktree/conflict.rs`
> // Get the HEAD commits for each worktree
>         let head1 = get_head_commit(&repo1, &self.branch)?;
>         let head2 = get_head_commit(&repo2, &other.branch)?;
>
>         // Find merge base between the two commits
>         let base_id = repo1.merge_base(head1, head2)?;
file: `src/check.rs`
> let has_merge_conflict = merge_conflicts.iter().any(|f| f == &repo_relative);
>         let has_active_changes = file_has_active_changes(&other_wt.path, &repo_relative);
file: `README.md`
> Clash detects merge conflicts **between all worktree pairs** during development, helping you/agent:

### 3. instance: Where an agent runtime has no hooks, the same guard is delivered as a standing instruction in project rules files telling the agent to run the check before editing; the README ranks the hook as preferred because it needs no remembering (unmeasured).
file: `README.md`
> IMPORTANT: Before editing any file, run `clash check <file>` to check for merge conflicts
> with other worktrees. If conflicts are detected, examine the conflicting files and adapt
> your approach to avoid or minimize them.
file: `README.md`
> A single line in your settings and every file edit is guarded — no prompts to remember, no commands to run:
