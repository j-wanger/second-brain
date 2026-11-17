---
repo: ImprintLab__git-context-controller
url: https://github.com/ImprintLab/git-context-controller
commit: 78e274e9f350dec75c236a0c0cc5f6f419df71b0
studied: 2026-11-16
files_read: [README.md, SKILL.md, CONTRIBUTING.md, references/file_formats.md, examples/sample_session.md, scripts/gcc_commit.sh, scripts/gcc_context.sh, scripts/gcc_cleanup.sh, scripts/gcc_init.sh, scripts/gcc_bridge.sh]
---
A Claude Code skill plus shell scripts that give a coding agent cross-session memory as a lean YAML index of git commit hashes, intents and decision notes, with detail reconstructed from git on demand (v2 of the "Git Context Controller" paper idea).

## Items

### 1. idea: Agent memory should store a pointer to the system of record plus intent, not a narrative copy; reserve free text for what the record cannot hold, such as rejected alternatives and trade-offs.
file: `SKILL.md`
> **Key principle**: `hash` is the pointer to git truth. `intent` is why. `note` is only for decisions git can't capture (rejected alternatives, trade-offs).

### 2. technique: A commit command runs a real git commit, then appends a short index entry (id, short hash, intent, optional note, branch, date) to index.yaml.
file: `scripts/gcc_commit.sh`
>   git commit -m "$INTENT_RAW"
>   HASH=$(git rev-parse --short HEAD)
>   BRANCH=$(git rev-parse --abbrev-ref HEAD)
file: `scripts/gcc_commit.sh`
>   echo "  - id: $NEXT_ID" >> "$ENTRY_FILE"
>   echo "    hash: $HASH" >> "$ENTRY_FILE"
>   echo "    intent: \"$INTENT\"" >> "$ENTRY_FILE"

### 3. technique: Tiered context retrieval: --summary prints one line per entry from the index with no git calls, --last N adds git show --stat per entry, --hash gives one commit's details, --decisions only entries with notes.
file: `scripts/gcc_context.sh`
>   --summary)
>     echo "# GCC Timeline (summary)"
file: `scripts/gcc_context.sh`
>         git show --stat --format="Author: %an%nDate: %ad%nMessage: %s%n" "$hash" 2>/dev/null || echo "(commit not found in history)"
file: `SKILL.md`
> 1. Run `scripts/gcc_context.sh --summary` for quick orientation
> 2. If more detail needed, run `scripts/gcc_context.sh --last 5`

### 4. technique: Memory is bounded by pruning the index to the last N entries (default 50) and removing experiment worktrees past a TTL (default 24h).
file: `scripts/gcc_cleanup.sh`
>     KEEP="${2:-50}"
>     echo "Pruning index to last $KEEP entries..."
file: `scripts/gcc_cleanup.sh`
> TTL_SECS=$(ttl_to_seconds "${TTL_RAW:-24h}")

### 5. instance: Alternative approaches are explored in separate git worktrees and merged back with a synthesis note of learnings; the skill also tells the agent to suggest a checkpoint after each coherent unit of work. (unmeasured)
file: `SKILL.md`
> 3. Append synthesis entry to timeline with intent + learnings as note
file: `SKILL.md`
> **Proactive behavior**: When `proactive_commits: true`, suggest a commit after:
> - Completing a function, module, or coherent unit of work
> - Fixing a bug and verifying the fix
> - Finishing a research/exploration phase with conclusions

### 6. instance: Claimed token cost of about 50 per entry vs about 500 in v1, and about 50 tokens for a session summary vs about 2500 loading all v1 markdown; stated estimates, no measurement in the repo. (unmeasured)
file: `README.md`
> - **Lean storage** -- ~50 tokens per entry vs ~500 in v1
file: `SKILL.md`
> **Cost**: ~50 tokens for summary vs ~2500 tokens loading all v1 markdowns.
