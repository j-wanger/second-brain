---
repo: dagoSte__squadra
url: https://github.com/dagoSte/squadra
commit: 79c2734808c03aeb5cf1270d3070fff4af41d1b0
studied: 2026-11-16
files_read: [README.md, SKILL.md, references/benchmark.md, references/context.md, references/skills/errata.md, references/work.md, docs/independent-review.md, scripts/registry.py, scripts/context_brief.py, scripts/errata.py, scripts/light_route.py, scripts/challenge.py, scripts/frozen_candidate.py]
---
Squadra is a skill plus a local CLI and event-sourced registry that coordinates several coding-agent windows (Claude Code, Codex, Cursor) on one project: a coordinator assigns tasks, builders prove and deliver frozen candidates, and a non-author reader of the other model reviews before close.

## Items

### 1. technique: Cross-model review is enforced at task creation and close: if Claude wrote it, the accepted code read must come from Codex and vice versa, unless a reason (max 2000 bytes) is recorded; a same-client read only adds to it.
file: `scripts/registry.py`
> CROSS_CLIENT_RULE = ("the read that counts comes from another client: Codex writes and Claude reads, Claude writes "
>                      "and Codex reads; a same-client read only adds to it")
file: `scripts/registry.py`
> REASON_BYTES = 2000
file: `scripts/registry.py`
>         require(not same, "same_client_reader: " + ", ".join(same) + " would read the work of " + owner + "; " +
>                 CROSS_CLIENT_RULE + ". Name a reader of another client, or record why with --same-client-reason")

### 2. technique: Proofs and reviews bind to a fingerprint of the frozen delivered candidate; any source change after proof invalidates it, and review or close on a drifted source is refused with the delta named.
file: `SKILL.md`
> - **R53 Bound proof and delivery.** The builder runs `prove` on frozen code and delivers with `deliver`; a source change invalidates the proof; review and close bind the delivered copy. [→](references/work.md)
file: `scripts/registry.py`
>     """Refuse a source that is not the delivered candidate, naming what moved."""
>     if current != task.get("candidate"):
>         raise Error("Candidate drift; " + hint + drift(task.get("candidate"), current))

### 3. technique: A bounded resume packet built from registry state, not transcripts: default cap 8000 characters (allowed 4000 to 32000); if mandatory continuation state does not fit, it refuses instead of silently dropping it, and omissions are listed.
file: `scripts/context_brief.py`
> DEFAULT_CHARS = 8000
> MIN_CHARS = 4000
> MAX_CHARS = 32000
file: `scripts/context_brief.py`
>     # Mandatory continuation metadata is never silently dropped to make space.
file: `scripts/context_brief.py`
>         raise Error('Context cap cannot hold mandatory state; use a larger --max-chars or read current task directly')
file: `references/context.md`
> This read-only command generates a resume packet from verified registry state.
> It reads no transcripts, does not inspect source files, writes no event or output
> file, calls no model, and does not compact or restart a client.

### 4. technique: Lessons from failures ("errata") are recorded with path/word triggers and a source red event, recalled at task brief/start (at most 5, scored 3 per matching path glob, 1 per word, +1 if marked ineffective), and marked ineffective when the mistake recurs.
file: `scripts/errata.py`
>     """At most five matching lessons, best first: 3 per matching path glob, 1 per word, +1 if already ineffective."""
file: `scripts/errata.py`
> SHOWN = 5
file: `references/skills/errata.md`
> | **trigger** | file globs (`--path`) and/or words (`--word`) that say when it applies | a lesson without a trigger never comes back: it is a diary note |
> | **source** | the task and the event that prove it: the read, the proof or the close | a lesson without evidence becomes an opinion read as a fact |

### 5. technique: A "light route" for small reversible changes with a hard policy (at most 80 lines in 4 files, 16 KiB changed bytes); exceeding it or a rejected read forces the full review route.
file: `scripts/light_route.py`
> POLICY = {"version": "light-v1", "lines": 80, "files": 4, "profile": "P2"}
file: `scripts/light_route.py`
> MAX_BYTES = 16 * 1024
file: `SKILL.md`
> - **R52 Light route.** `task --route light` (light-v1: at most 80 lines in 4 files, 16 KiB) for small reversible changes; outside the limits or after a rejected read, `route --full`.

### 6. technique: A defect fix must be shown real by running the same oracle on original, remedy and a positive control: "matched" only when the original fails by assertion (exit 1) and the others pass (exit 0); import errors, missing files and timeouts are instrument errors, not defects.
file: `scripts/challenge.py`
>         if (outcomes['original']['outcome']=='assertion' and outcomes['original']['native_rc']==1 and
>                 all(outcomes[k]['outcome']=='passed' and outcomes[k]['native_rc']==0 for k in ('remedy','positive')) and
file: `references/benchmark.md`
> `matched` requires AssertionError/native1 on the original and pass/native0 on the remedy
> and positive control, without instrument errors or uncertain stops. Import errors,
> missing files and timeouts do not demonstrate a defect.

### 7. idea: Give an independent reviewer a fresh context holding only the frozen candidate, task and contract rather than the parent conversation, and return short findings plus artifact references while keeping raw logs out of the chat.
file: `references/context.md`
> Keep lane prompts focused. Where delegation is already authorized, give an
> independent reader the frozen candidate, task and relevant contract with a fresh
> context; avoid inheriting the entire parent conversation for a narrow check.
> Send short findings and artifact references back, keeping raw logs outside the chat.

### 8. idea: Comparing reviewer models needs a preregistered manifest, an oracle withheld from the run until scoring, controls and repeated samples, and separate cohorts when permission profiles differ; one turn shows no superiority.
file: `references/benchmark.md`
> The manifest registers in advance the oracle SHA, fixtures/HEAD, arms, requested
> client/model, author provenance, 1–10 repetitions and a timeout of 1–3600 seconds.
> It does not contain the oracle: `bench-run` never receives it; `bench-score` requires it
> after the responses.
file: `references/benchmark.md`
> Prepare candidates with actual author provenance, fresh turns, equal trace visibility
> and equivalent capabilities. Default review profiles are **asymmetric**: Codex has a
> read-only shell; Claude has only Read/Glob/Grep. Report separate cohorts until they are
> comparable.
file: `references/benchmark.md`
> Repeated samples and positive/negative controls are necessary for quality inferences;
> one turn or the self-test does not demonstrate Squadra's superiority.

### 9. instance: Fixed review/build budgets per cycle (3 plan reads, 1 build plus 2 fixes, 2 code reads), extendable only by the human, and a stated cost and cap before any paid call. (unmeasured)
file: `SKILL.md`
> - **R51 Budgets.** Budgets are fixed before the cycle (3 plan reads, 1 build + 2 fixes, 2 code reads); at the limit keep candidate and findings; only the owner extends with `decision --extend-budget`. [→](references/work.md)
file: `SKILL.md`
> - **R27 Cost before money.** Before any paid call state the expected cost and a cap, stop at the cap and report the spend; no secret key in chat, logs or files. [→](references/work.md)

### 10. instance: A runner exiting 0 without a completed turn or valid answer counts as failure, and acknowledgements, decisions and receipts must be real registry events, never inferred from chat. (unmeasured)
file: `SKILL.md`
> - **R56 Completed turns.** A runner exit 0 without a completed turn, coverage or valid answer fails; `changes-required` is not acceptance. [→](references/work.md)
file: `SKILL.md`
> - **R65 Real receipts.** Real ACKs, decisions, pauses and native receipts are mandatory and never inferred from chat; an unwritable registry is declared, never claimed saved. [→](references/work.md)
