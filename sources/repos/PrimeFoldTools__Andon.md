---
repo: PrimeFoldTools__Andon
url: https://github.com/PrimeFoldTools/Andon
commit: 4571888a55a9e0e05ed9b060472fd7a1b56382b5
studied: 2026-11-16
files_read: [README.md, AGENTS.md, DEFECT_LEDGER.md, incidents/001-configured-is-not-running.md, docs/THE_OPERATORS_CODE.md, hooks/claim_check_hook.py, hooks/pipe_guard_hook.py, hooks/auto_orient.py, scripts/memory_rotate.py, scripts/check_ledger.py, scripts/mutation_check_tool_evidence.py, agents/memory-steward.md]
---
A Claude Code / Codex plugin kit that applies Lean defect handling to agent work: a Stop hook that gates "done" claims on verification evidence, a PreToolUse guard against test commands whose exit status lies, a memory index loaded at session start, and a defect ledger whose controls expire.

## Items

### 1. idea: When the agent writes both the claim and the evidence, no content check can separate honest evidence from a self-alibi; the lever is the evidence channel (harness-recorded runs), not the content.
file: `DEFECT_LEDGER.md`
> **Root cause:** No content check can separate an honest entry from a self-alibi when the agent writes both the claim and the evidence: quoting yourself is exactly what an honest agent does too. The lever is the *channel*, not the content. (This argument is @w-30x's, on #2.)

### 2. technique: Stop hook detects done-claims by regex and requires a fresh (15-minute) same-session log entry sharing at least 1 content token with each claim; subjectless claims fall back to same-session freshness.
file: `hooks/claim_check_hook.py`
> CLAIM_CHECK_FRESH_MIN = 15      # minutes — log entries newer than this count as fresh
file: `hooks/claim_check_hook.py`
> OVERLAP_MIN_TOKENS = 1          # a fresh log entry must share >=N content tokens with the claim
file: `hooks/claim_check_hook.py`
>             if session_id and esid != session_id:
>                 continue  # another session's (or a session-less) entry cannot alibi this claim

### 3. technique: Optional evidence mode credits only passing allowlisted test runs recorded in the harness transcript; backgrounded, timed-out or reinterpreted results are not credited, and any later file edit cancels the credit.
file: `hooks/claim_check_hook.py`
> _UNTRUSTED_RESULT_KEYS = ("backgroundTaskId", "timedOutAfterMs", "returnCodeInterpretation")
file: `hooks/claim_check_hook.py`
>             if edits:
>                 credited = False  # the run predates this edit: it no longer proves anything
file: `DEFECT_LEDGER.md`
> A first version parsed arbitrary shell and checked separators; four rounds of review kept finding lines where the parser and the shell disagreed (a `#` comment swallowing a newline, a mid-word quote, `pipefail` "set" inside a dead branch). The fix was to stop parsing shell and accept only an allowlisted grammar.

### 4. technique: A PreToolUse guard denies a test command piped without pipefail or followed by `||`, before it runs, and tells the agent how to rerun it so its status is honest.
file: `hooks/pipe_guard_hook.py`
> It denies a Bash command when an allowlisted verification command (the same list as
> claim-check: pytest, npm test, cargo test, ... or CLAIM_CHECK_VERIFY_COMMANDS) is
>   - piped into anything (`|` or `|&`) with no `set -o pipefail` earlier in the command, or

### 5. finding: Replayed over the author's own sessions, the pipe guard would have refused about 1 in 24 Bash calls, each a test run whose status would have been hidden; it ships off by default for that reason.
file: `README.md`
> It is **off by default**: replayed over the author's own sessions it would have refused about 1 in 24 Bash calls, each one a test run whose status would have been hidden.
limits: one author's session history; no count of sessions or calls stated.

### 6. finding: The done-claim detector caught 4 of 13 ordinary done-claims; additive patterns raised it to 11 of 13 with 0 new false fires and 0 lost detections on the accumulated corpus; result-claims ("the tests pass") stay undetected by design.
file: `DEFECT_LEDGER.md`
> **Defect:** The claim detector caught 4 of 13 ordinary done-claims. `Implemented the migration.` fired; `I've implemented the migration.` — how agents actually write — did not. `Task complete!` and `The fix is in place.` passed unseen. Reported with a repro in issue #3.
file: `DEFECT_LEDGER.md`
> **Result:** 11 of 13 on the reported set; 0 new false fires and 0 lost detections in the accumulated corpus. The two still missed are result-claims (`the tests pass`, `CI is green`), left deliberately — see the entry below, which is why.
limits: a 13-example reported set plus the repo's own checked-in corpus; inputs outside the corpus can still expose regressions (stated in D-016).

### 7. finding: Three enforcement hooks looked live (configured, green tests, hundreds of log records) but failed 72 times in one session because the execute bit was missing; tests invoked them through an interpreter, the harness invoked them directly.
file: `incidents/001-configured-is-not-running.md`
> During a session on September 10, 72 unique invocation failures were recorded across three hooks. The records were present in the transcript but not acted on. The execute bit was missing from all three scripts.
file: `incidents/001-configured-is-not-running.md`
> The test suite invokes the pre-tool gate script through a Python interpreter subprocess. Interpreter invocation does not require the execute bit. The tests were calling the script through a path that couldn't reproduce the production failure.
limits: single incident; duration of exposure unknown; whether autonomous mode (which activates the PreToolUse gate) was running is not established.

### 8. technique: Mutation-check the guards: apply one textual mutation at a time to the hook and require the test suite to fail, because a "blocks" test passes trivially against code that blocks everything.
file: `scripts/mutation_check_tool_evidence.py`
> A "blocks" test passes trivially against code that blocks everything, so a green suite
> alone does not show that each guard is load-bearing. This script copies hooks/ to a temp
> dir, applies ONE textual mutation at a time to claim_check_hook.py, runs
> hooks/tests/test_tool_evidence.py against the copy, and expects it to FAIL (be killed).

### 9. technique: A UserPromptSubmit hook injects the project's MEMORY.md index once per session, capped at 8000 bytes on whole-line boundaries, with a truncation pointer to the file.
file: `hooks/auto_orient.py`
>   4. It injects the index ONCE per session (not every turn — that would waste context).
>      Turn it off with AUTO_ORIENT=off.
>   5. It caps the index text at 8000 bytes (a one-line header and a truncation note are
file: `hooks/auto_orient.py`
>         text = "".join(kept).rstrip() + "\n\n…[truncated — open the file for the rest]"

### 10. technique: Every active countermeasure carries a review_by date at most 365 days out; a checker run in the test suite fails the build when the date passes, so forgotten controls break loudly.
file: `scripts/check_ledger.py`
>   - an active control (experimental / test / stable) has no review_by, or its
>     review_by date has passed (the todo_or_die pattern: the date is a promise to
>     re-check, and the build breaks when the promise lapses);
>   - an active control's review_by is before its modified date, or more than
>     MAX_REVIEW_DAYS (365) after it (a far-off date would defeat the promise);

### 11. instance: Ship enforcement gates in warn mode with an env-var escape and promote to block only once tuned; a block-by-default gate that jammed a legitimate turn lost the operator's trust. (unmeasured)
file: `DEFECT_LEDGER.md`
> **Countermeasure:** Default to *warn*; provide an env-var escape; promote to *block* only after it's been tuned. Make every gate advisory until proven.

### 12. technique: An advisory check flags the memory index for consolidation when it exceeds 200 lines or 25000 bytes, handing it to a memory-steward role that merges duplicates and prunes dead pointers.
file: `scripts/memory_rotate.py`
> Caps (override via env):  MEMORY_LINE_CAP (default 200) · MEMORY_BYTE_CAP (default 25000)
file: `agents/memory-steward.md`
> - Merges duplicate notes; fixes stale facts (turn "next week" into an actual date).
