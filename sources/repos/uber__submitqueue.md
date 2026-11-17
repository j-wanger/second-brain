---
repo: uber__submitqueue
url: https://github.com/uber/submitqueue
commit: efa0e292ff219cee8c9a7e220ada10a02923529e
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, .agents/skills/autoreview/SKILL.md, .agents/skills/autoreview/review.md, .agents/skills/autoreview/lenses.md, .agents/skills/autoreview/scripts/review-scope.py, .agents/skills/autoreview/scripts/review_scope_test.py, CONTRIBUTING.md, doc/rfc/index.md, .github/PULL_REQUEST_TEMPLATE.md, doc/retro/pr-1000.txt]
---
A speculative merge queue (Go) for large monorepos. The agent-relevant part is its `autoreview` skill: a multi-subagent code-review workflow with a planner, parallel lens reviewers and a rechecking consolidator, fed by a deterministic scope/smell script.

## Items

### 1. technique: Review skill runs as planner, one parallel lens subagent per assignment, then consolidator; parent only relays outputs verbatim and gives each subagent nothing from the conversation that wrote the change.
file: `.agents/skills/autoreview/SKILL.md`
> The review runs in subagents. Subagents cannot start subagents of their own, so this parent context coordinates three phases and relays their outputs verbatim. It never reads the diff, runs checks, opens changed files, or writes findings itself.
>
> Every subagent is a general-purpose subagent on the inherited model, run in the foreground. Give each one only what its prompt below names: nothing from the conversation that wrote the change.

### 2. technique: Consolidator must reopen every cited path:line and confirm the causal claim before admitting a finding; unopened findings are dropped, and each is logged as admitted, merged or dropped.
file: `.agents/skills/autoreview/review.md`
> - Recheck before you admit. For every candidate finding, open its cited `path:line` in the review tree and the supporting locations its evidence names, and confirm the causal claim yourself. A finding you did not open is dropped, not admitted on the reviewer's word. Record each one in the recheck log: admitted with the location you opened, merged into another, or dropped with the reason.

### 3. technique: Review coverage is counted, not judged: every assigned file must land in Read, Partial or Unread; a skimmed file is Partial, and only zero Partial/Unread/missing yields "complete" coverage, reported separately from verdict and verification.
file: `.agents/skills/autoreview/review.md`
> - `Read` lists only files you read end to end. A file you skimmed, read only partly, or know only by its test names goes under `Partial` with the line ranges you did read, even if you judge the rest unimportant.
file: `.agents/skills/autoreview/review.md`
> - Build the coverage ledger by counting, not judging. For each assignment, every file under `Files` is in exactly one bucket: `Read`, `Partial`, `Unread`, or missing from all three. A failed assignment puts all its files in `Unread`. Coverage is `complete` only when `Partial`, `Unread`, and missing are all zero and no material question is open. Do not reclassify a partial read as complete because the unread part looks minor; list it under Not reviewed instead.

### 4. technique: A deterministic script greps added diff lines for candidate "smells" (sleep in tests, error-string asserts, NewFactory in extensions, internal names); reviewers must confirm or drop each, since a smell is not a finding.
file: `.agents/skills/autoreview/scripts/review-scope.py`
> if is_test and re.search(r"time\.Sleep\s*\(", text):
>         results.append(("SMELL", "sleep"))
file: `.agents/skills/autoreview/lenses.md`
> Confirm or drop every candidate smell the prompt forwards. A smell is not a finding until the code supports it.

### 5. instance: Work is split so each reviewer can read its files completely (split above 15 files or about 1,200 changed lines, at most 12 assignments, never drop a file), and lenses run one at a time (unmeasured).
file: `.agents/skills/autoreview/review.md`
> - Group readable files by Bazel package (the nearest `BUILD.bazel`), and docs by directory. Merge small groups in the same top-level area; split a group above 15 files or about 1,200 changed lines.
file: `.agents/skills/autoreview/review.md`
> - Aim for at most 12 assignments. Past that, raise the group size; never drop a file.
file: `.agents/skills/autoreview/review.md`
> - Run your lenses one at a time: finish one and set its notes aside before reading the next brief.

### 6. instance: Reviewer findings must carry impact, reproduction or caller trace, smallest fix and a verification step; unestablished impact becomes a question, and added unneeded surface counts as material (unmeasured).
file: `.agents/skills/autoreview/lenses.md`
> Report a finding only when the changed code creates a reachable material impact. Added surface counts as material: a package, interface, adapter, file, dependency, workflow, or call the stated intent does not need is a should-fix, because it is code every later change has to carry and the first thing a human reviewer asks about. Say what breaks if it is deleted; if nothing does, the fix is to delete it.

### 7. instance: Agent instructions keep one source of truth: AGENTS.md is canonical and CLAUDE.md is a copy the reviewer is told not to read separately; checks run against a detached worktree so local edits do not skew them (unmeasured).
file: `.agents/skills/autoreview/review.md`
> `AGENTS.md` in the repository is the source of truth; `CLAUDE.md` is a copy, so do not read it separately. Execute only the section your prompt names.
file: `.agents/skills/autoreview/review.md`
> Checks and reading run against a tree that is exactly the reviewed target, so local edits never block or skew them.

### 8. instance: The agent instruction file is the human contributor guide too: CONTRIBUTING sends people to AGENTS.md, titled "Architecture Guide", for layout, conventions and style (unmeasured).
file: `CONTRIBUTING.md`
> 2. Review the [Architecture Guide](AGENTS.md) to understand project layout, conventions, and code style.
file: `CONTRIBUTING.md`
> - Follow the existing code style and patterns described in the [Architecture Guide](AGENTS.md).
