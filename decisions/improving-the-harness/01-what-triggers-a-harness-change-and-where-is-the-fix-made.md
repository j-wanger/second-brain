---
id: improving-the-harness/1
theme: improving-the-harness
question: What triggers a harness change, and where is the fix made?
principle: Drive harness changes from signals in real use, captured from records rather than recall, and fix each failure class once at its shared point.
check: 'Inspect where failure signals come from, the trial list, then take the latest eligible trial cause, either the last failure class with two or more logged occurrences or the last credible level A or B failure that started a trial, and its fix commit. PASS: rework, escaped defects and rule violations are written to a log by code (from reverts, sign-off records or session corrections) with no manual tagging step; every trial cites two independent logged occurrences, a stated standing correction, a logged agent request, or one credible logged failure at cost level A (irreversible) or B (compounding), which also starts containment at once (a single ordinary level C failure is only a note; two independent level C occurrences open a trial), and action-level consent and guards still apply to every action; open trials carry a cost-level-times-uncertainty rank; the fix diff touches one shared helper, runner or prompt file all occurrences pass through, with any prompt edit limited to lines named by a failing-versus-passing run comparison recorded with the fix. PARTIAL: some signal types need a person to file them, trials are unranked, or the fix sits at a shared point but its prompt edit has no recorded run comparison. GAP: no automatic log (changes start from recalled or self-tagged reports), or the fix is per-case patches or a whole-prompt rewrite.'
status: proposed
ideas:
- close-the-production-loop
- grow-the-harness-from-agent-asks
- fix-the-class-at-a-shared-point
- localize-the-edit-site
loose: []
from:
- improving-the-harness/1
- improving-the-harness/2
audit: open
---
**Default:** Drive harness changes from signals in real use, captured from records rather than recall, and fix each failure class once at its shared point. Failure signals are rework, escaped defects and actions against a signed-off rule, taken from reverts, sign-off records and session corrections, never from someone remembering to tag them. One occurrence of a failure is a note; a second independent occurrence opens a trial, except that one credible failure at cost level A (irreversible) or B (compounding) starts containment and a trial at once (owner answer severity-exception-for-harness-trials = b, 2026-11-25); open trials are ranked by cost level times uncertainty, irreversible level first, per [decision: "Which controls should an agent action get, given what it costs to get it wrong?"]. Two real-use signals are not failures and skip the wait: a standing correction a person states is enforced now per [decision: "Where are standing corrections enforced?"], and an agent's stated request for a tool or context it lacked is built as a trial when it arises (unmeasured). A defect in harness code itself (a wrong tool path, a crash) is a plain bug, fixed when found as in [decision: "Where do evaluators and eval tasks come from?"]; the wait governs changes to prompts, rules, checks and process. Inside a prompt or skill, edit only the lines a contrast of failing and passing runs of the same task implicates; never rewrite the whole prompt from run-level feedback.
**Why:** A signal that depends on someone remembering to tag it fails silently, and case-by-case fixes are re-derived and drift, as one review prompt did across three copied variants. Rewrites from whole-run feedback fixed one task and broke others, while an edit where failing and passing runs diverge stays local. Building what the agent asked for in real sessions grew one verification harness (ten of fifteen asks built over about four weeks, unmeasured).
**Changes when:** A repeat falls inside the run-to-run uncertainty of its measure [decision: "How sure is a score, and how many runs and labels does it need?"]: count it as noise, not as a second independent occurrence. None known yet for the fix site or for agent requests.

## Open
- Cross-reference note 2026-11-26 for the owner-approved context-engineering/9 (sources/owner/2026-11-26-walkthrough-context-engineering-9-instruction-repair.md): that decision lets an unmeasured instruction repair proceed with its limit stated through the permitted review and authorization paths; this decision's pending recorded-contrast rule does not override that path. Flagged for this decision's own turn, not adopted here; its substantive policy is unchanged and pending.
- Re-audit after the severity exception was added (2026-11-25): the refuting check has not yet been run against this text.
- Conflict (context-engineering/9 vs improving-the-harness/1): A recurring failure is traced to an ambiguous clause in a skill, and no behaviour check exists. context-engineering/9 says to remove the clause with a named person's approval. improving-the-harness/1 says to edit only lines that a recorded failing-versus-passing run contrast implicates, and its check scores a prompt edit without that recorded comparison as PARTIAL. The person-approved removal context-engineering/9 requires is downgraded by improving-the-harness/1.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-25: Default: severity exception added from owner answer severity-exception-for-harness-trials = b (sources/owner/2026-11-25-answer-severity-exception-for-harness-trials-answered-3a505200b4db.md); level C still waits for a second occurrence. Orchestrator edit, outside batch b191.
- 2026-11-25: check aligned with the severity exception (owner answer severity-exception-for-harness-trials = b): PASS now admits one credible level A or B failure as a trial's cause, with containment; one ordinary level C failure does not, two independent level C occurrences do; action-level consent and guards still apply; the sampling instruction names the latest credible A or B case too. audit set from passes to open: the earlier pass judged the 2026-11-24 text, not this one. Orchestrator edit outside b191 content verification; b191's review target v3 includes it as decision context (v1 f2491593 and v2 416bf5ec held the earlier check text).
- 2026-11-26: Open note added on the owner-approved context-engineering/9; body and audit unchanged.
