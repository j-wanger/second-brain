---
repo: smtg-ai__claude-squad
url: https://github.com/smtg-ai/claude-squad
commit: ce1ffb4392b01f38e2c4599c7c84d2a93973b138
studied: 2026-11-16
files_read: [README.md, session/instance.go, session/tmux/tmux.go, session/git/worktree_ops.go, session/git/diff.go, daemon/daemon.go]
---
A Go terminal app that runs several CLI coding agents (Claude Code, Codex, Gemini, Aider) in parallel, each in its own tmux session and git worktree, with a diff view and an optional auto-accept daemon.

## Items

### 1. technique: Each agent session gets its own git worktree on a fresh branch from HEAD, the start commit is recorded, and the review diff is taken against it (untracked files included via `git add -N`)
file: `session/git/worktree_ops.go`
> 	// Create a new worktree from the HEAD commit
> 	// Otherwise, we'll inherit uncommitted changes from the previous worktree.
> 	// This way, we can start the worktree with a clean slate.
file: `session/git/worktree_ops.go`
> // recordBaseCommit stores the commit the session starts from. Diffs are computed
> // against it, so leaving it unset makes every git diff invocation fail with an
> // ambiguous argument error once the session is running.
file: `session/git/diff.go`
> 	// -N stages untracked files (intent to add), including them in the diff
> 	_, err := g.runGitCommand(g.worktreePath, "add", "-N", ".")

### 2. technique: Auto-yes mode screen-scrapes the agent's terminal for a known approval string per agent and presses Enter; a background daemon polls all sessions to do this while the UI is closed
file: `session/tmux/tmux.go`
> 	if t.program == ProgramClaude {
> 		hasPrompt = strings.Contains(content, "No, and tell Claude what to do differently")
> 	} else if strings.HasPrefix(t.program, ProgramAider) {
> 		hasPrompt = strings.Contains(content, "(Y)es/(N)o/(D)on't ask again")
> 	} else if strings.HasPrefix(t.program, ProgramGemini) {
> 		hasPrompt = strings.Contains(content, "Yes, allow once")
> 	}
file: `daemon/daemon.go`
> 					if _, hasPrompt := instance.HasUpdated(); hasPrompt {
> 						instance.TapEnter()

Note: approval is coupled to UI text, so a changed prompt string silently disables (or misfires) it; the trust step also presses Enter on Claude's "new MCP server" screen, approving MCP servers with no check.
file: `session/tmux/tmux.go`
> 		if strings.Contains(content, "Do you trust the files in this folder?") ||
> 			strings.Contains(content, "new MCP server") {

### 3. technique: Agent activity is detected by hashing the captured pane content each tick and comparing it to the previous hash
file: `session/tmux/tmux.go`
> 	if !bytes.Equal(t.monitor.hash(content), t.monitor.prevOutputHash) {
> 		t.monitor.prevOutputHash = t.monitor.hash(content)
> 		return true, hasPrompt
> 	}

### 4. technique: Pausing a session commits dirty work locally to its branch and removes the worktree, keeping the branch so the session can resume later
file: `session/instance.go`
> // Pause stops the tmux session and removes the worktree, preserving the branch
file: `session/instance.go`
> 		// Commit changes locally (without pushing to GitHub)
> 		commitMsg := fmt.Sprintf("[claudesquad] update from '%s' on %s (paused)", i.Title, time.Now().Format(time.RFC822))
