---
repo: Balanov__uncut
url: https://github.com/Balanov/uncut
commit: 0beea8f7a25ba340512ed4f5ce3b80f6b8ffe063
studied: 2026-11-16
files_read: [README.md, BENCHMARKS.md, docs/show-hn.md, internal/harness/run.go, internal/harness/tools.go, internal/harness/session.go, cmd/uncut/main.go]
---
A minimal headless coding-agent harness (one Go binary, four tools, OpenAI-compatible Chat Completions) whose design contract is "lossless": no context compaction, no output truncation, and loud failure instead of silent cuts.

## Items

### 1. technique: Treat a provider output-limit stop (finish_reason length or max_tokens) as an error and reject the partial answer instead of presenting it as success
file: `internal/harness/run.go`
> 		if choice.FinishReason == "length" || choice.FinishReason == "max_tokens" {
> 			return result, fmt.Errorf("%w (finish_reason=%s); no partial answer is accepted", ErrProviderTruncated, choice.FinishReason)
> 		}
file: `README.md`
> | `3` | Provider returned `finish_reason=length` or `max_tokens`; partial answer rejected |
> | `4` | `--max-steps` reached before a final answer |

### 2. technique: No context management at all: the full message history is resent on every model call and tool descriptions promise untruncated file and command output, so overflow surfaces as a provider error
file: `internal/harness/run.go`
> 		response, err := r.Provider.Complete(ctx, CompletionRequest{
> 			Model: r.Model, Messages: cloneMessages(r.Messages), Tools: ToolDefinitions(), MaxTokens: r.MaxTokens,
> 		})
file: `internal/harness/tools.go`
> 				Description: "Run a shell command in the workspace. Return the complete combined stdout/stderr and exit code without truncation.",
file: `README.md`
> UNCUT does not truncate, summarize, or rewrite valid UTF-8 prompts, stored messages, file contents, or command output. It does not extend a model's context window, and it cannot control provider-side processing. When the context or output limit is exceeded, the provider may reject or cut the response; UNCUT surfaces that failure instead of hiding it.

### 3. technique: Edit tool requires the old string to occur exactly once; zero or multiple matches return an error to the model
file: `internal/harness/tools.go`
> 	count := bytes.Count(content, []byte(old))
> 	if count != 1 {
> 		return "", fmt.Errorf("old occurs %d times; exactly one occurrence is required", count)

### 4. technique: Append-only JSONL session synced to disk after every message; a partial or invalid record on resume is an explicit error, never silently dropped
file: `internal/harness/session.go`
> 	if err := s.file.Sync(); err != nil {
> 		return fmt.Errorf("sync session: %w", err)
> 	}
file: `internal/harness/session.go`
> 				return nil, fmt.Errorf("read session record %d (refusing to ignore a partial or invalid record): %w", lineNumber, err)

### 5. instance: Short fixed system prompt telling the agent not to claim success without evidence, with workspace AGENTS.md appended in full (unmeasured)
file: `cmd/uncut/main.go`
> const defaultSystemPrompt = "You are a coding agent working in a local workspace. Use the available tools to complete the user's request. Inspect before editing. Run relevant checks. Do not claim success without evidence. File tools are scoped to the workspace; shell commands run from its root."
file: `cmd/uncut/main.go`
> 			system += "\n\nProject instructions (AGENTS.md):\n" + string(content)

### 6. finding: A loopback-provider proof showed 442,400 bytes of file plus prompt and 213,018 bytes of command output reached the provider unchanged, and a length cut gave exit 3 with zero bytes of partial output
file: `BENCHMARKS.md`
> | Large UTF-8 file and piped prompt | All **442,400 bytes** arrived unchanged; the third request resumed the exact full history |
> | Combined stdout/stderr | All **213,018 bytes** arrived unchanged, including explicit newlines |
file: `BENCHMARKS.md`
> | Provider truncation | `finish_reason=length` produced exit 3 and zero bytes of partial stdout |
file: `BENCHMARKS.md`
> This suite proves UNCUT's transport and control-flow behavior for the tested cases. It does not prove that a provider preserves context internally, accepts an arbitrarily large request, or produces a correct answer.
limits: transport and control-flow tests against a deterministic local provider, Windows amd64; not a model-quality benchmark; does not show the provider preserves context or accepts large requests.

### 7. instance: A workspace path check on file tools is not a sandbox when the agent also has a shell; the harness says so and defers isolation to a container (unmeasured)
file: `README.md`
> **UNCUT is not a sandbox.** The model can execute shell commands with your operating-system user's permissions. Workspace checks on file tools do not constrain what a shell command can access. Run untrusted tasks in a disposable container or isolated environment, and review sessions and changes yourself.
