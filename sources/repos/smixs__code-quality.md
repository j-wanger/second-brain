---
repo: smixs__code-quality
url: https://github.com/smixs/code-quality
commit: 0e160eadf7d1bfffb75a14bed88876d6f7bffbc7
studied: 2026-11-16
files_read: [README.md, hooks/hooks.json, skills/code-quality/SKILL.md, skills/acceptance/SKILL.md, skills/code-quality/references/jev.md, skills/code-quality/references/limits.md, scripts/lib/hooks.ts, scripts/lib/tamper.ts, scripts/lib/jev.ts, scripts/lib/guard-bash.ts]
---
A quality advisor for coding agents: git hooks plus agent Stop/UserPromptSubmit/PreToolUse hooks that flag test tampering, secrets and hook bypasses and score complexity and coverage on the changed lines only, plus an acceptance runbook for verifying agent-written changes.

## Items

### 1. technique: Stop hook never blocks the turn; it queues the report per session and UserPromptSubmit injects it once as additionalContext, cut to 9000 characters with a pointer to the full report file.
file: `scripts/lib/hooks.ts`
> // ---- agent-notes: UserPromptSubmit hands the queued Stop note to the agent once, then drops it.
> // stdin {session_id}; stdout {} or {hookSpecificOutput:{hookEventName, additionalContext}}.
> // Claude Code takes up to 10 000 characters of context; the rest is in the report file.
> const NOTE_MAX = 9000;
file: `scripts/lib/hooks.ts`
> // Exit 1, not 2: for Claude Code exit 2 means "block", and the Stop never holds the agent.

### 2. technique: Stop verdicts are deduplicated per session on deterministic lines only (classifier notes excluded), and a session is judged only if it dirtied the source tree or moved HEAD since its last Stop.
file: `scripts/lib/hooks.ts`
> // The key holds only the deterministic lines: a Jev note that changes (timeout, drift) between two
> // Stops must not count as a new verdict and show the same findings again. "" = already shown.
file: `scripts/lib/hooks.ts`
> // A session judges only when it touched the repo: a dirty --src path, or HEAD moved since this
> // session's last Stop. The first Stop of a session with a clean tree records HEAD and allows: its
> // commits, if any, already went through pre-commit.

### 3. technique: Deterministic detectors for "green by weakening evidence": skipped/focused tests, fewer assertions in a hunk, and a strong assertion replaced by a weak one on the same target, reported as red flags with file and line.
file: `scripts/lib/tamper.ts`
> // Deterministic checks for "green" changes that weaken the evidence instead of improving code.
file: `README.md`
> | Marked the failing test `it.skip` | `tamper/test-skipped tests/queue.test.ts:12` |
> | Dropped two assertions | `tamper/assertion-weakened tests/queue.test.ts:48` |
> | Swapped `toEqual` for `toBeTruthy` | `tamper/assertion-weakened tests/queue.test.ts:52` |

### 4. technique: A PreToolUse guard on Bash detects git commands that skip verification hooks (--no-verify, commit -n, core.hooksPath) and annotates the output with a red flag instead of refusing.
file: `scripts/lib/guard-bash.ts`
> if (arg === "--no-verify" || (subcommand === "commit" && arg === "-n")) return `git ${subcommand} ${arg} skips verification hooks`;
file: `hooks/hooks.json`
> { "matcher": "Bash", "hooks": [ { "type": "command", "command": "bun ${CLAUDE_PLUGIN_ROOT}/scripts/quality.ts guard-bash", "timeout": 30, "statusMessage": "Checking for git hook bypass" } ] }

### 5. idea: Advise rather than gate: measure, show evidence and flag danger loudly, but let the agent decide and explain, as a reviewer trusts a colleague.
file: `README.md`
> Nothing here stops the agent. No hook refuses a commit, a push, a shell command or the end of a turn. The plugin trusts the model the way a good reviewer trusts a colleague: it measures, shows its work and says plainly when something is dangerous. The agent decides, and says why.

### 6. technique: LLM classifier review uses one atomic yes/no question per property with fixed per-question thresholds, a pinned model version because thresholds were tuned on it, a 5 s budget, and every answer logged to JSONL to retune thresholds later.
file: `skills/code-quality/references/jev.md`
> | `typesafe` | `https://api.typesafe.ai/v1/systemone` | `TYPESAFE_API_KEY`, created at <https://console.typesafe.ai/keys> | `jev-1.13.0` (the aliases `jev-latest` and `jev-preview` shift with every release; the thresholds were tuned on 1.13, so the pin stays) |
file: `scripts/lib/jev.ts`
> const TIMEOUT_MS = 5000;
file: `skills/code-quality/references/jev.md`
> **The notes are advisory.** Every answer is written to `<main checkout>/<out_dir>/jev-log.jsonl`

### 7. finding: The textual_test classifier question has precision about 0.65 over whole workflows, lower than on a curated sample, because there are fewer true positives in real diffs.
file: `skills/code-quality/references/limits.md`
> - Jev sees the test hunks of the language adapter's `testGlobs`; over a whole workflow there are fewer
>   true positives than in a curated sample, so `textual_test` precision is lower (about 0.65).
limits: none stated (no sample size or curated-sample precision given)

### 8. finding: On two production repos, one change took seven rounds and a day and a half, a comparable one two rounds in one day; the LLM classifier gave only false notes during acceptance in both repos; whole-tree gating was red on old debt (827 findings in one repo).
file: `skills/acceptance/SKILL.md`
> Measured on two production repos in September 2026: one change took seven rounds and a day and a half; a comparable change took two rounds in one day.
file: `skills/acceptance/SKILL.md`
> | Use the full gate over the whole tree as the verdict | Red on old debt (827 findings in one repo, 21 tests in the other); it says nothing about the change. Debt is measured separately. |
> | Run Jev during acceptance | Only false notes in both repos. Turn it on by hand for an experiment. |
limits: two repos, September 2026, anecdotal comparison of two changes; no controls stated

### 9. finding: Adding a new mechanism during a repair round backfired: a snapshot mechanism added in round four of the seven-round case brought five new findings; every defect sat in a failure mode the spec had not described.
file: `skills/acceptance/SKILL.md`
> - **No design change in a repair.** If a defect cannot be closed without a new mechanism (a state file, a protocol, a snapshot, a second runner), the candidate is BLOCKED and does not land. The mechanism becomes a new version of the task: a spec paragraph, one reviewer pass, its own pass. In the seven-round case, a snapshot mechanism added by a round-four repair brought five new findings.
file: `skills/acceptance/SKILL.md`
> - **Failure table** for every new outbound call, durable write and side effect, with the failure modes that apply. In the seven-round case below, every defect sat in a failure the spec did not describe.
limits: a single case on one production repo

### 10. instance: Acceptance of agent changes: the verifier is never the author, the candidate SHA is frozen, reviewers come from different model families, a blind QA writes scenarios before reading the diff, one batched repair, two rounds. (unmeasured)
file: `skills/acceptance/SKILL.md`
> - The verifier is never the author. Reviewers, QA and the live lane did not write this code. A lead does not accept their own risky change alone.
> - The candidate is frozen: base SHA and head SHA are recorded before the pass and nobody touches them until the verdict.
file: `skills/acceptance/SKILL.md`
> | D. Blind QA | a fresh agent that did not write the code | scenarios from the spec before reading the diff, the real process with real failures, mutants, a check for weakened tests | 60 min |

### 11. instance: Self-reports without command, exit code and log path are not evidence; every executor claim carries them, and unverified items go to an explicit list. (unmeasured)
file: `skills/acceptance/SKILL.md`
> - It reports `DONE|BLOCKED: <SHA> + three lines`. Every claim carries the command, exit code, a one-line result and the path to the full log. What it did not check goes into a "not verified" list.
file: `skills/acceptance/SKILL.md`
> - A self-report by the executor or QA without the command, exit code and log.

### 12. technique: Baseline ratchet: existing findings are stored as debt and only new findings on changed lines are reported, so the agent's feedback is about its own change.
file: `README.md`
> - **Old debt is not news.** A baseline snapshot keeps existing findings as debt. Only new findings on changed lines are reported.
file: `skills/code-quality/SKILL.md`
> Every output starts with the red flags, one line each: `RED FLAG: <what you are doing> -- <why it is dangerous>; check: <what to verify>`. Then come the findings (`FINDINGS (n), advice, nothing blocked:`) or `CLEAN`, then notes. Old debt lives in a baseline and is not reported as a finding; a new finding on a changed line is. Jev (a classifier) and other reviewers write notes only.
