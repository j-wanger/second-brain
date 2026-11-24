This module is a best-effort text check used by a commit gate for agent shell commands. Given a bash or PowerShell command string, `verifierPipeReason` returns a reason when a later `git commit` could depend on the exit status of a pipeline whose status is masked by its last stage (no `pipefail`), and null otherwise. `liveText` (not shown) blanks quoted text, comments and heredoc bodies while keeping character positions, and inlines command and backtick substitutions as ` ( ... ) `. A `;` or newline after a pipeline discards its status; constructs such as `&&`, `||`, `then`/`do`, `$?`, `wait` and an active bash `set -e` consume it.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/pipe-guard.mjs`, lines 15-32

```js
const QUOTED_GIT_PATH = /^(?:git(?:\.exe)?|.+[\\/]git(?:\.exe)?)$/iu;
const QUOTED_WORD_BOUNDARY = /[\s;&|(){}]/u;
const COMMIT_LEFT_NEIGHBOURS = /[\s;&|(){}\\/`]/u;
const COMMIT_COMMAND = /git(?:\.exe)?\s+(?:(?:-[\w-]+(?:=[^\s;&|()]+)?)(?:\s+[^\s;&|()]+)?\s+)*commit\b/iyu;
const BRACKET_OPENERS = new Set(["(", "{"]);
const BRACKET_CLOSERS = new Set([")", "}"]);
const STATUS_SEPARATORS = new Set([";", "\n", "\r"]);
const REDIRECTION_NEIGHBOURS = new Set(["<", ">"]);
const BASH_ESCAPED_HIDDEN = /[\s|&;(){}<>$`#'"\\]/u;
// contract: R-2351 — shell words and spellings whose grammar consumes pipeline status.
const BASH_STATUS_READER_WORDS = new Set(["then", "do"]);
const BASH_STATUS_CLOSER_WORDS = new Set(["fi", "done", "esac"]);
const BASH_STATUS_EXPANSION = /^(?:\$\?|\$\{\?\})/u;
const POWERSHELL_STATUS_EXPANSION = /^(?:\$\?|\$\{\?\}|\$LASTEXITCODE\b)/iu;
const BASH_BACKGROUND_WAIT = /(?:^|[;&\r\n])\s*wait\b/iu;
const BASH_ERREXIT_CHANGES = /(?:^|[;&{}\r\n]|\b(?:then|do)\b|(\$?\())\s*set\s+(?:([+-])([a-z]*e[a-z]*)|([+-])o\s+errexit)\b/giu;
const POWERSHELL_LAST_EXIT_CODE = /^\$LASTEXITCODE\b/iu;
const POWERSHELL_CMDLET_NAME = /^[a-z]+-[a-z][\w]*$/iu;
```

`packages/nana-pack/lib/pipe-guard.mjs`, lines 412-588

```js
function commitIndexes(live) {
	const commits = [];
	for (const match of live.matchAll(/git(?:\.exe)?/giu)) {
		const at = match.index ?? 0;
		if (at > 0 && !COMMIT_LEFT_NEIGHBOURS.test(live[at - 1])) continue;
		COMMIT_COMMAND.lastIndex = at;
		if (COMMIT_COMMAND.test(live)) commits.push(at);
	}
	return commits;
}

function pipelineStarts(live) {
	const starts = [];
	let pipelineOpen = false;
	let expectingCommand = false;
	for (let i = 0; i < live.length; i++) {
		const ch = live[i];
		if (ch === "|" && live[i - 1] !== "|" && live[i + 1] !== "|") {
			if (!pipelineOpen) starts.push(i);
			pipelineOpen = true;
			expectingCommand = true;
			if (live[i + 1] === "&") i++;
			continue;
		}
		if ((ch === "\n" || ch === "\r") && expectingCommand) continue;
		if (ch === " " || ch === "\t") continue;
		if (STATUS_SEPARATORS.has(ch) || (ch === "&" && live[i + 1] === "&") || (ch === "|" && live[i + 1] === "|")) {
			pipelineOpen = false;
			expectingCommand = false;
			if ((ch === "&" || ch === "|") && live[i + 1] === ch) i++;
		} else if (ch === "&" && !REDIRECTION_NEIGHBOURS.has(live[i - 1]) && !REDIRECTION_NEIGHBOURS.has(live[i + 1])) {
			pipelineOpen = false;
			expectingCommand = false;
		} else if (pipelineOpen) expectingCommand = false;
	}
	return starts;
}

function bracketClosers(live) {
	const closers = new Map();
	const stack = [];
	for (let i = 0; i < live.length; i++) {
		if (BRACKET_OPENERS.has(live[i])) stack.push(i);
		else if (BRACKET_CLOSERS.has(live[i]) && stack.length > 0) closers.set(stack.pop(), i);
	}
	return closers;
}

function bashErrexitStates(live, pipes, closers) {
	const changes = [...live.matchAll(BASH_ERREXIT_CHANGES)].map((match) => ({
		end: (match.index ?? 0) + match[0].length,
		sign: match[2] ?? match[4],
	}));
	const states = [];
	const scopes = [];
	let active = false;
	let change = 0;
	let cursor = 0;
	for (const pipe of pipes) {
		for (; cursor < pipe; cursor++) {
			if (live[cursor] === "(" && closers.has(cursor)) {
				scopes.push({ close: closers.get(cursor), active });
			} else if (live[cursor] === ")" && scopes.at(-1)?.close === cursor) {
				active = scopes.pop().active;
			}
			while (change < changes.length && changes[change].end <= cursor + 1) {
				active = changes[change].sign === "-";
				change++;
			}
		}
		states.push(active);
	}
	return states;
}

function wordAt(text, at) {
	const match = text.slice(at).match(/^[a-z]+\b/iu);
	return match?.[0].toLowerCase() ?? "";
}

function nextCommandReadsStatus(live, start, dialect, powershellNativeStatus) {
	let depth = 0;
	for (let i = start; i < live.length; i++) {
		const ch = live[i];
		if (dialect !== "powershell" && ch === "$" && BASH_STATUS_EXPANSION.test(live.slice(i))) return true;
		if (dialect === "powershell" && ch === "$" && BASH_STATUS_EXPANSION.test(live.slice(i))) return true;
		if (dialect === "powershell" && powershellNativeStatus && POWERSHELL_LAST_EXIT_CODE.test(live.slice(i))) return true;
		if (BRACKET_OPENERS.has(ch)) { depth++; continue; }
		if (BRACKET_CLOSERS.has(ch)) { if (depth > 0) depth--; continue; }
		if (depth > 0) continue;
		if ((ch === "&" && live[i + 1] === "&") || (ch === "|" && live[i + 1] === "|") || STATUS_SEPARATORS.has(ch)) break;
	}
	return false;
}

function powershellPipelineEndsInCmdlet(live, pipe, end) {
	let command = pipe + (live[pipe + 1] === "&" ? 2 : 1);
	for (let i = command; i < end; i++) {
		if (live[i] === "|" && live[i - 1] !== "|" && live[i + 1] !== "|") {
			command = i + (live[i + 1] === "&" ? 2 : 1);
		}
	}
	while (command < end && isWhitespace(live[command])) command++;
	if (live[command] === "&") {
		command++;
		while (command < end && isWhitespace(live[command])) command++;
	}
	const name = live.slice(command, end).match(/^[a-z][\w-]*/iu)?.[0] ?? "";
	return POWERSHELL_CMDLET_NAME.test(name);
}

function statusReadAfterPipeline(live, pipe, dialect, errexitActive, closers) {
	if (dialect !== "powershell" && errexitActive) return pipe;
	let start = pipe + (live[pipe + 1] === "&" ? 2 : 1);
	while (start < live.length && isWhitespace(live[start])) start++;
	let awaitingPipelineCommand = false;
	for (let i = start; i < live.length; i++) {
		const ch = live[i];
		if (BRACKET_OPENERS.has(ch)) {
			const close = closers.get(i);
			if (close === undefined) return -1;
			i = close;
			awaitingPipelineCommand = false;
			continue;
		}
		if (BRACKET_CLOSERS.has(ch)) continue;
		if (ch === "|" && live[i - 1] !== "|" && live[i + 1] !== "|") {
			awaitingPipelineCommand = true;
			if (live[i + 1] === "&") i++;
			continue;
		}
		if (isWhitespace(ch)) {
			if (awaitingPipelineCommand) continue;
		} else awaitingPipelineCommand = false;
		if ((ch === "&" && live[i + 1] === "&") || (ch === "|" && live[i + 1] === "|")) return i;
		if (dialect !== "powershell" && ch === "&" && !REDIRECTION_NEIGHBOURS.has(live[i - 1]) && !REDIRECTION_NEIGHBOURS.has(live[i + 1])) {
			const wait = live.slice(i + 1).match(BASH_BACKGROUND_WAIT);
			return wait ? i + 1 + (wait.index ?? 0) : -1;
		}
		if (!STATUS_SEPARATORS.has(ch)) continue;

		let next = i;
		while (next < live.length && (STATUS_SEPARATORS.has(live[next]) || live[next] === " " || live[next] === "\t")) next++;
		if ((live[next] === "&" && live[next + 1] === "&") || (live[next] === "|" && live[next + 1] === "|")) return next;
		const word = wordAt(live, next);
		if (dialect !== "powershell" && BASH_STATUS_READER_WORDS.has(word)) return next;
		if (BRACKET_CLOSERS.has(live[next]) || (dialect !== "powershell" && BASH_STATUS_CLOSER_WORDS.has(word))) {
			i = next + (word ? word.length : 1) - 1;
			continue;
		}
		const powershellNativeStatus = dialect === "powershell" && !powershellPipelineEndsInCmdlet(live, pipe, i);
		return nextCommandReadsStatus(live, next, dialect, powershellNativeStatus) ? next : -1;
	}
	return -1;
}

/** Return a reason if a later commit reads an unprotected pipeline's status. */
export function verifierPipeReason(command, dialect = "bash") {
	const live = liveText(command, dialect);
	const commits = commitIndexes(live);
	if (commits.length === 0) return null;
	const initialPipefail = dialect !== "powershell"
		&& /^\s*set\s+-(?:o|[a-z]*o)\s+pipefail(?:;|&&|\n)/i.test(live)
		&& !/\bset\s+\+o\s+pipefail\b/i.test(live);
	if (initialPipefail) return null;
	const pipes = pipelineStarts(live);
	const closers = bracketClosers(live);
	const errexitStates = dialect === "powershell" ? [] : bashErrexitStates(live, pipes, closers);
	for (let i = 0; i < pipes.length; i++) {
		const pipe = pipes[i];
		const read = statusReadAfterPipeline(live, pipe, dialect, errexitStates[i] ?? false, closers);
		if (read >= 0 && commits[commits.length - 1] > read) {
			return "A pipeline runs before git commit without active pipefail; rerun the verifier without a masking pipe or enable pipefail first.";
		}
	}
	return null;
}
```
