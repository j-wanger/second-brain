---
repo: github__gh-stack
url: https://github.com/github/gh-stack
commit: bd0a32504f9ae9f795875a9e6bb90ff7408fda08
studied: 2026-11-16
files_read: [AGENTS.md, .github/copilot-instructions.md, skills/gh-stack/SKILL.md, skills/gh-stack/references/stack-design.md, skills/gh-stack/references/troubleshooting.md, cmd/utils.go, internal/config/config.go]
---
A GitHub CLI extension for stacked branches and pull requests, written in Go, that ships an agent skill (SKILL.md plus three reference files) telling coding agents how to drive it non-interactively.

## Items

### 1. technique: The CLI decides interactivity from a TTY check with explicit overrides, and the agent skill lists a safe flag form for every command because under a PTY bare commands open prompts or TUIs and block forever
file: `internal/config/config.go`
> func (c *Config) IsInteractive() bool {
> 	return !c.NonInteractive && (c.ForceInteractive || c.Terminal.IsTerminalOutput())
file: `skills/gh-stack/SKILL.md`
> `gh stack` branches on whether **stdout is a TTY**. Piped, most commands error cleanly or print
> static text; under a PTY the same commands open a prompt or a full-screen TUI and block forever.
> Agent harnesses differ, so always pass the flags below instead of relying on that detection.

### 2. technique: Agent-facing CLI contract: JSON state on stdout, human status on stderr, and typed exit codes 1 to 10, each mapped in the skill to a recovery action
file: `skills/gh-stack/SKILL.md`
> `gh stack view --json` writes JSON to **stdout**. Status messages go to **stderr** — do not parse
> them, branch on exit codes instead.
file: `cmd/utils.go`
> 	ErrConflict          = &ExitError{Code: 3}  // rebase conflict
file: `cmd/utils.go`
> 	ErrModifyRecovery    = &ExitError{Code: 10} // modify session interrupted, recovery required
file: `skills/gh-stack/SKILL.md`
> | 8 | Stack file locked | Another `gh stack` process is writing; retry after ~5s |

### 3. instance: Skill uses progressive disclosure: a short SKILL.md names three reference files, each with a trigger saying when to open it, and tells the agent not to preload them (unmeasured)
file: `skills/gh-stack/SKILL.md`
> Open the reference whose trigger matches the task; no need to preload all three.
file: `skills/gh-stack/SKILL.md`
> - `references/stack-design.md` — read before creating a stack, when deciding how many layers to
>   use, what belongs in each one, or whether work belongs in a new stack.

### 4. instance: Agent skill tells the agent to plan the decomposition into dependent review layers before writing code, since splitting finished work afterwards is the failure mode (unmeasured)
file: `skills/gh-stack/references/stack-design.md`
> The failure mode to avoid is writing everything on one branch and trying to split it afterwards.
> If a task is large enough to warrant a stack, create the stack at the start.
file: `skills/gh-stack/references/stack-design.md`
> A layer that cannot be described in one sentence is usually two layers.
