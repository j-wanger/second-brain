---
repo: BekirEfeoglu__proof-of-green
url: https://github.com/BekirEfeoglu/proof-of-green
commit: 539f28dd668960779c07179f4ba43dfa77de46e7
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/superpowers/specs/2026-10-31-proof-of-green-design.md, gate.cjs, core/policy.cjs, core/detect.cjs, adapters/claude.cjs, adapters/common.cjs, adapters/codex.cjs]
---
proof-of-green is a Stop hook for Claude Code and Codex CLI that refuses to let a coding agent end its turn when it edited code and no test command passed after the last edit, judging only from the commands the agent ran and their real exit codes.

## Items

### 1. idea: Judge an agent's "done" from what it actually executed and the real exit codes, not from what it wrote about the result; a gate that trusts an agent-written "VERIFIED" line can be faked.
file: `README.md`
> A Stop hook for Claude Code and Codex CLI that keeps the agent from saying "done" when it changed code and no test passed after the change. It reads the commands the agent actually ran and their real exit codes. It never runs tests itself and never trusts text the agent wrote about them. When something is missing it sends the agent back once, so the agent either runs the tests or tells you plainly why it can't.
file: `README.md`
> | claude-verify-before-stop | Trusts a "VERIFIED" line the agent writes | The agent can fake it; no exit codes |

### 2. technique: Stop decision over an append-only ledger of edit and command records: find the last code edit's sequence number, take test commands after it, allow only if the latest passed; otherwise block once, with a reason naming up to 5 files and an honest-exit clause.
file: `core/policy.cjs`
> const MAX_FILES = 5;
file: `core/policy.cjs`
> const ESCAPE = ' If this project has no tests, or the user asked you not to run them, say so plainly and finish.';
file: `core/policy.cjs`
>   if (o.enabled !== true || o.stopHookActive === true || !Array.isArray(records)) return { action: 'allow' };
file: `core/policy.cjs`
>   const lastEditSeq = edits[edits.length - 1].seq;
>   const tests = recs.filter((r) => r.kind === 'command' && r.isTest === true && r.seq > lastEditSeq);
>   const last = tests[tests.length - 1];
> 
>   if (last && last.result === 'pass') return { action: 'allow' };
>   if (last && last.result !== 'fail') return { action: 'allow', systemMessage: UNVERIFIED };

### 3. technique: A test only counts if its exit code is the one the agent saw: every separator after the first test segment must be `&&`; `;`, `||`, pipes without pipefail and background runs make the result masked, and the block reason then names the masking command.
file: `README.md`
> The exit code the agent sees has to be the test's own. So every command after the first test command must be joined with `&&`:
file: `README.md`
> | `npm test \|\| true` | no | masks the result |
file: `adapters/claude.cjs`
>       // A background run reports success when it starts, not when the tests finish.
>       isTest: !background && isTestCommand(input.command, config.testPatterns),
file: `core/policy.cjs`
>     head = `proof-of-green: you changed code (${files}) and a test command ran after that change, but its exit code was hidden: \`${shortCommand(hidden.command)}\`. Run the tests again so the exit code is the test's own: join anything after the test with \`&&\`, and don't pipe its output or chain other commands with \`;\`.`;

### 4. technique: Block at most once per stop attempt (honour `stop_hook_active`), and fail open: any exception inside the gate returns an empty allow and is logged, so the gate can never trap a session.
file: `gate.cjs`
>   } catch (err) {
>     try { logError(ledgerDir(agent || 'claude', env), err); } catch { /* fail open */ }
>     return '{}';
>   }
file: `docs/superpowers/specs/2026-10-31-proof-of-green-design.md`
> - It blocks at most once per stop attempt, so an agent facing red or missing tests can still finish by reporting that honestly.
> - It never locks a session: any internal error allows the stop.

### 5. technique: Per-subagent verification: records carry the subagent's agent_id; at SubagentStop a subagent is judged only on its own records, and the parent's Stop excludes subagents that have not stopped yet, adding a note instead.
file: `adapters/claude.cjs`
>       // Judge the subagent on all of its own records, whatever the parent's turn: a background
>       // subagent can outlive the turn that started it. decide() compares its last edit with later tests.
file: `adapters/claude.cjs`
>       const own = { ...ledger, records: ledger.records.filter((r) => r.agent === agent) };
file: `adapters/common.cjs`
> // The parent's current turn without the records of subagents that have not stopped yet: they
> // are judged at their own SubagentStop. A running subagent with an edit yields a note.

### 6. technique: Shell commands that write code files (redirections, `sed -i`, `cp`, `mv`, `rm`, `git apply`) are parsed as edits with in-command order kept, closing the bypass where an agent edits through the shell to dodge an edit-tool hook.
file: `CHANGELOG.md`
> - Shell commands that write a code file now count as edits, on Claude Code and Codex: `>` and `>>` redirections, `tee`, `sed -i`, `perl -i`, and PowerShell's `Set-Content`, `Add-Content` and `Out-File`. Before, an agent could change code with `sed -i` and stop without a test. Other ways of writing files through the shell are listed under Known limits.
> - Order inside one command is kept: `sed -i ... a.js && npm test` allows the stop, `npm test && sed -i ... a.js` blocks it.

### 7. instance: The block message tells the agent how to finish honestly but never how to disable the gate; and the gate checks that some test passed, not that it covers the changed code. (unmeasured)
file: `docs/superpowers/specs/2026-10-31-proof-of-green-design.md`
> The block message never mentions how to disable the gate.
file: `README.md`
> - The gate checks that a test command passed, not that it tests the code you changed. A narrow test that exits 0 satisfies it.
