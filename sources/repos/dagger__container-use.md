---
repo: dagger__container-use
url: https://github.com/dagger/container-use
commit: 2e43e625e95216b719ec9338f4034fd3a0be2734
studied: 2026-11-16
files_read: [README.md, rules/agent.md, rules/rules.go, environment/README.md, environment/note.go, environment/environment.go, mcpserver/tools.go, mcpserver/args.go, repository/repository.go, repository/git.go, examples/security.md]
---
An MCP server that gives each coding agent its own container plus git branch, so several agents can work in parallel and every action is recorded in git for human review.

## Items

### 1. technique: Each agent environment is a git branch backed by a container; every command and file change is auto-committed to that branch, and command logs and container state are stored as git notes
file: `environment/README.md`
> 4. **Everything gets committed** to the environment's Git branch automatically
> 5. **Container state snapshots** are stored as Git notes using `container-use-state` ref
> 6. **Operation logs** are stored as Git notes using `container-use` ref
file: `environment/note.go`
> func (n *Notes) AddCommand(command string, exitCode int, stdout, stderr string) {
> 	msg := fmt.Sprintf("$ %s", strings.TrimSpace(command))
file: `mcpserver/tools.go`
> stdout, runErr := env.Run(ctx, command, shell, request.GetBool("use_entrypoint", false))
> 			// We want to update the repository even if the command failed.

### 2. technique: Every tool takes a one-sentence "explanation" argument for why it is called, and that text becomes the git commit message for the change, giving a per-action rationale trail
file: `mcpserver/args.go`
> explanationArgument = mcp.WithString("explanation",
> 		mcp.Description("One sentence explanation for why this tool is being called."),
file: `repository/git.go`
> _, err = RunGitCommand(ctx, worktreePath, "-c", noHooks, "commit", "--allow-empty", "--allow-empty-message", "-m", explanation)

### 3. technique: Tool results carry behavioral instructions for the agent: warn the user that uncommitted host changes are excluded, forbid switching environments without permission, and say background processes ignore later file changes
file: `mcpserver/tools.go`
> CRITICAL: You MUST inform the user that the repository %s has uncommitted changes that are NOT included in this environment. The environment was created from the last committed state only.
file: `mcpserver/tools.go`
> result := string(out) + "\n\nDO NOT change environments without explicit permission from the user"
file: `mcpserver/tools.go`
> Background commands are unaffected by filesystem and any other kind of changes. You need to start a new command for changes to take effect.

### 4. technique: In single-tenant mode the server remembers the session's environment so tools drop the environment-id argument, and creating a second environment fails unless allow_replace is set
file: `mcpserver/tools.go`
> // this allows api optimizations where environment_id is not required and allows claude tasks inherit their parent's envs
file: `mcpserver/tools.go`
> allowReplace := request.GetBool("allow_replace", false) // Default false to prevent accidental environment replacement
file: `mcpserver/tools.go`
> return nil, fmt.Errorf("environment_id %s already exists for this session. Tools can be used directly. You can environment_open %s for more information, or set allow_replace=true to destructively replace it", currentEnvID, currentEnvID)

### 5. instance: The agent rules file routes all file and shell work through the sandbox tools, bans direct git use inside the environment, and requires the agent to tell the user how to inspect its work (unmeasured)
file: `rules/agent.md`
> ALWAYS use ONLY Environments for ANY and ALL file, code, or shell operations—NO EXCEPTIONS—even for simple or generic requests.
file: `rules/agent.md`
> You MUST inform the user how to view your work using `container-use log <env_id>` AND `container-use checkout <env_id>`. Failure to do this will make your work inaccessible to others.
