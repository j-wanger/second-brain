---
repo: Ataraxy-Labs__weave
url: https://github.com/Ataraxy-Labs/weave
commit: ef8ec2e835a12dd72d082efe5707855ea339d1d8
studied: 2026-11-16
files_read: [README.md, SKILL.md, CHANGELOG.md, crates/weave-mcp/src/server.rs, crates/weave-cli/src/land.rs]
---
weave is a Git merge driver that merges at the level of parsed code entities (functions, classes, keys) instead of lines, aimed at many agents editing one repo, with a gate that labels agent- or resolver-produced merges before they land, and an MCP server exposing it to agents.

## Items

### 1. finding: A per-file merge gate cut the error rate of a cheap model's accepted merges from 22.0% to 9.5% in a blind evaluation.
file: `crates/weave-cli/src/land.rs`
> //! In a blind evaluation, a cheap model's accepted merges behind this gate were
> //! wrong 9.5% of the time, against 22.0% without it — plus one rule added
> //! since, DROPPED, after an answer that kept only one side of a conflict block
> //! passed it.
limits: model, sample size and number of trials not stated; the gate checks each file on its own three stages, so cross-file effects are outside it; one rule (DROPPED) was added after the evaluation.

### 2. technique: Gate an LLM resolver's merge answer with structural checks (markers left, parse, lost one-sided lines, duplicates, dangling names) and never write a refused answer; label results PROVEN / VERIFIED / REFUSED.
file: `crates/weave-cli/src/land.rs`
> //! * **REFUSED** — nothing above holds. The file keeps its conflict markers and
> //!   stays unmerged in the index; the resolver's answer is never written.
file: `crates/weave-cli/src/land.rs`
> /// 1. **MARKERS** — a conflict-marker line kind neither side has.
> /// 2. **PARSE** — the candidate must parse (tree-sitter) when every present
> ///    side does.
file: `README.md`
> These labels describe merge checks, not proof that the program behaves correctly. The gate checks individual files for problems such as lost changes, duplicates, and invalid syntax; it does not establish cross-file or runtime correctness.

### 3. finding: Replaying the first 500 merge commits of five repos (4,971 file merges), weave resolved 344 conflicts git could not, with 86 regressions; human-match of wins ranged 33% to 72%.
file: `README.md`
> Across all five repos: 344 wins on 4,971 file merges (0.5.2 measured 83 wins on 4,517), with 86 total
> regressions spread across every repo (0.5.2 measured 3, all on TypeScript).
file: `README.md`
> | [git/git](https://github.com/git/git) | C | 1,701 | 183 | 23 | 72% |
> | [Flask](https://github.com/pallets/flask) | Python | 67 | 15 | 1 | 33% |
file: `README.md`
> Replayed against real merge commits from five long-lived open-source repositories. For each of the first 500 merge commits per repo, weave re-runs the merge (base/ours/theirs from the actual git history) and compares its output to both Git's line merge and the human-authored merge commit.
limits: the README states the earlier run's commit window was not recorded so cross-run comparisons for git, Go and TypeScript are indicative only; the baseline is a diff3 implementation (diffy) that disagrees with git merge-file on some cases; 3 of 86 regressions are a known guard false-positive; most regression increase is deliberate tightening.

### 4. technique: A test asserts every MCP tool description is "action-shaped": it must contain a when-to-use word (use, call, before, after, prefer...), because agents read tool descriptions, not docs.
file: `crates/weave-mcp/src/server.rs`
> /// Every description names when to reach for the tool or how to read its
> /// output, not just what it computes — the point of a tool description is
> /// to substitute for a manual an agent will never read: agents read tool
> /// descriptions and point-of-need lines, not docs.
file: `crates/weave-mcp/src/server.rs`
>         const SIGNAL: &[&str] = &[
>             "use ",
>             "call ",
>             "before ",
>             "after ",
>             "prefer ",
file: `crates/weave-mcp/src/server.rs`
>     fn no_description_promises_removed_features() {

### 5. idea: A tool that can return nothing should say what an empty result means, so the agent does not read silence as success.
file: `crates/weave-mcp/src/server.rs`
> No results means no entity currently has more than one agent's claim on it — it is not a guarantee that a later git merge will be clean.
file: `SKILL.md`
>    the file as you just edited it — against the three merge stages: markers
>    left behind, lines both sides kept that went missing, anything stated more
>    often than either side stated it, references that no longer resolve. One
>    verdict line per file, always a sentence, never a bare empty result:

### 6. technique: Conflict output names the guard that refused the auto-merge and quotes the disputed lines, so an agent can resolve from the marker without diffing the file.
file: `SKILL.md`
> 1. **Read the `refused_by:` line first.** It names the guard that declined to
>    auto-merge and quotes the exact line(s) both sides disagree about — that's
>    usually enough to resolve on the spot.

### 7. technique: An entity-level edit tool validates each edit before writing (refuses parse breaks or silent renames), applies batches all-or-nothing, and can run a test command in the same call.
file: `crates/weave-mcp/src/server.rs`
> Every edit is validated before writing. Disk errors may leave partial writes; inspect the files before retrying. Returns which entities were added, modified and deleted. then: \"<test command>\" runs it right after writing and returns its result in this response (edit and check in one call).
file: `README.md`
>   text inside it, add one before or after it, delete it, or create a file. A batch is all or
>   nothing, and an edit that breaks the parse or quietly renames an entity is refused.

### 8. instance: Multi-agent coordination uses advisory entity claims in a CRDT, separate from the stateless merge; crashed agents' claims are not reaped. (unmeasured)
file: `README.md`
> - **Entity claims are advisory, not enforced.** `weave_claim_entity` and `weave experimental claim` are
>   cooperative locks inside the CRDT coordination layer; weave does not stop a second agent
>   (or you) from editing a claimed entity anyway.
> - **Crashed agents aren't reaped.** `weave_agent_heartbeat`'s liveness timestamp is informational;
