---
repo: wedow__ticket
url: https://github.com/wedow/ticket
commit: 194b71a8bbc3771da1ce9f579395937c976bbddc
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, CHANGELOG.md, plugins/README.md, ticket]
---
A single-file bash, git-backed issue tracker aimed at AI coding agents: each ticket is a markdown file with YAML frontmatter in `.tickets/`, with dependency tracking, a ready queue and plugins.

## Items

### 1. technique: Store agent task state as one markdown file per ticket, so agents grep and read only the relevant ticket instead of loading a monolithic JSONL file into context.
file: `README.md`
> Tickets are markdown files with YAML frontmatter in `.tickets/`. This allows AI agents to easily search them for relevant content without dumping ten thousand character JSONL lines into their context window.
file: `ticket`
>     local file="$TICKETS_DIR/${id}.md"

### 2. technique: A `ready` command gives the agent a work queue: open or in-progress tickets whose dependencies are all closed, computed over frontmatter with awk.
file: `ticket`
>         # Find ready tickets: active with all deps closed
>         for (id in statuses) {
>             status = statuses[id]
>             if (status != "open" && status != "in_progress") continue
file: `ticket`
>                     if (dep != "" && statuses[dep] != "closed") {
>                         ready = 0
>                         break

### 3. technique: Tool input is made tolerant of agent quirks: ticket IDs are whitespace-trimmed and partially matched, with an explicit error on ambiguous matches.
file: `ticket`
>     # Trim leading/trailing whitespace (handles Claude/agent quirks)
>     read -r id <<< "$id"
file: `ticket`
>         echo "Error: ambiguous ID '$id' matches multiple tickets" >&2
file: `CHANGELOG.md`
> - Ticket ID lookup now trims leading/trailing whitespace (fixes issue with AI agents passing extra spaces)

### 4. instance: Agent onboarding is a one-line pointer in CLAUDE.md/AGENTS.md telling the agent to run `tk help` on demand, instead of pasting tool docs into context (unmeasured).
file: `README.md`
> This project uses a CLI ticket system for task management. Run `tk help` when you need to use it.
> ```
> 
> Claude Opus picks it up naturally from there. Other models may need additional guidance.

### 5. instance: Task tracker replaces a SQLite-plus-daemon design with plain files in git, to avoid sync state that drifts from the agent's edits (unmeasured).
file: `README.md`
> `tk` was written as a full replacement for [beads](https://github.com/steveyegge/beads). It shares many similar commands but without the need for keeping a SQLite file in sync or a rogue background daemon mangling your changes.
