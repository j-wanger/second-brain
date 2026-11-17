---
repo: datalad__datalad
url: https://github.com/datalad/datalad
commit: 1813fa5c88a5d944c919cd54c511a6baee6b4845
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, CONTRIBUTING.md, CHANGELOG.md, docs/testing-speedup-proposal.md, docs/designs/run-merge/01-subdatasets-merges.md]
---
DataLad is a git and git-annex based data management tool; it is not an agent project, but its repo carries agent-facing guidance on shared instruction files, commit attribution and the length of agent-written changelog entries.

## Items

### 1. instance: One tool-neutral AGENTS.md holds the agent instructions, and CLAUDE.md only imports it, so every coding assistant reads the same rules; the file points agents to CONTRIBUTING.md as the authority instead of restating it. (unmeasured)
file: `CLAUDE.md`
> Guidance for AI coding assistants is shared across tools in `AGENTS.md`:
> 
> @AGENTS.md
file: `AGENTS.md`
> You MUST read `CONTRIBUTING.md` before making any code changes, commits, or pull requests.
file: `AGENTS.md`
> Do NOT guess or assume conventions — read the file. Additional documentation

### 2. instance: Accountability for agent-made commits stays with the human: the person running the assistant is the git author, the assistant is credited only in a Co-authored-by trailer, and sandbox placeholder identities are not used. (unmeasured)
file: `CONTRIBUTING.md`
> - Do *not* let an assistant be the commit **author**; the person running it
>   is the author and is responsible for the change.  Commits authored by e.g.
file: `CONTRIBUTING.md`
> - Likewise, do commit under **your own** author email.  Sandboxes often
>   default to a placeholder such as `Test User <test@example.com>`, and such
>   addresses get registered by squatter accounts which GitHub then credits

### 3. instance: Agent-drafted summaries run long because the agent has the whole investigation in context and reports it; the guidance is to write the entry last, from user-visible behavior only, and cut it to a stated budget (about 40 words). (unmeasured)
file: `CONTRIBUTING.md`
> Fragments drafted with an AI assistant tend to run several times longer than
> that, since the assistant has the entire investigation in context and reports
> it.  If you use one, write the fragment last, from the user-visible behavior
> alone, and cut it back to the scale above.
file: `AGENTS.md`
> write the entry last and for users, and keep it to about 40 words.  Use the
