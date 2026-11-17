---
repo: re-cinq__shift-log
url: https://github.com/re-cinq/shift-log
commit: 7dee44af336f697ec2e8b6d5596bf81802f3b058
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, cmd/store.go, cmd/show.go, cmd/resume.go, internal/agent/agent.go, internal/agent/summariser.go, internal/agent/claude/hooks.go, internal/agent/claude/claude.go, internal/storage/conversation.go, internal/storage/compress.go, docs/multi-agent-test-plan.md, openspec/changes/archive/2026-02-07-commit-scoped-conversations/proposal.md]
---
A Go CLI that captures coding-agent conversation transcripts (Claude Code, Codex, Copilot, Gemini, OpenCode) and attaches them to the commits they produced as Git Notes, so the reasoning behind a change travels with the repo and can be searched, summarised or resumed.

## Items

### 1. technique: A PostToolUse hook on Bash checks whether the command is a git commit; if so it stores the agent's transcript as a Git Note on HEAD under a dedicated ref
file: `internal/agent/claude/hooks.go`
> 		Matcher: "Bash",
> 		Hooks: []HookCmd{
> 			{
> 				Type:    "command",
> 				Command: "shiftlog store",
> 				Timeout: 30,
file: `internal/agent/agent.go`
> func IsGitCommitCommand(command string) bool {
> 	return strings.Contains(command, "git commit") ||
> 		strings.Contains(command, "git-commit")
file: `README.md`
> Shiftlog uses [Git Notes](https://git-scm.com/docs/git-notes) to attach conversations to commits, stored under `refs/notes/shiftlog` to keep `git log` clean.

### 2. idea: Agent provenance belongs with the code: keying the conversation to the commit lets reviewers see how and why a change was made, and lets a later session resume from that commit
file: `README.md`
> In order to understand _how_ and _why_ a commit was made, we need to see the conversation that led to it.
file: `cmd/resume.go`
> 	Long: `Restores a coding agent session from a commit with a stored conversation,
> checks out the commit, and launches the coding agent with the restored session.

### 3. technique: Summary prompt drops system messages, thinking and tool results, keeps user/assistant text plus tool names only, and truncates from the start to fit a 50000-char budget so the most recent turns survive
file: `internal/agent/summariser.go`
> 	DefaultMaxPromptChars = 50000
file: `internal/agent/summariser.go`
> // It filters out thinking blocks, tool results, tool inputs, and system messages,
> // keeping user/assistant text and tool use names. Truncates from the beginning
> // if the result exceeds maxChars.
file: `internal/agent/summariser.go`
> 		// Truncate from the beginning, keeping the most recent content
> 		transcript = "[... earlier conversation truncated ...]\n" + transcript[len(transcript)-budget:]

### 4. technique: Commit-scoped transcript view: the parent commit's note, if from the same session, supplies the last entry UUID, and only entries after it are shown; the git graph is the boundary, no state file
file: `internal/storage/conversation.go`
> 		if stored.SessionID != currentSessionID {
> 			return "", ""
> 		}
file: `internal/storage/conversation.go`
> 		lastUUID := transcript.GetLastEntryUUID()
> 		if lastUUID != "" {
> 			return parent, lastUUID
> 		}
file: `openspec/changes/archive/2026-02-07-commit-scoped-conversations/proposal.md`
> - Git commit graph determines conversation boundaries (no external state files)

### 5. technique: Per-commit effort record: turns and input, output, cache-creation and cache-read tokens from the transcript are stored alongside each commit's conversation
file: `cmd/store.go`
> 	stored.Effort = &storage.Effort{
> 		Turns:                    transcript.Turns,
> 		InputTokens:              transcript.Usage.InputTokens,
> 		OutputTokens:             transcript.Usage.OutputTokens,
> 		CacheCreationInputTokens: transcript.Usage.CacheCreationInputTokens,
> 		CacheReadInputTokens:     transcript.Usage.CacheReadInputTokens,
> 	}

### 6. technique: Post-commit fallback discovers the active session by a session-start marker plus a staleness check on transcript modification time (10 minutes)
file: `internal/agent/claude/claude.go`
> 	// Validate session is still active (transcript modified recently)
file: `internal/agent/claude/claude.go`
> 	const staleTimeout = 10 * time.Minute
> 	if time.Since(info.ModTime()) > staleTimeout {
> 		return nil, nil
> 	}
