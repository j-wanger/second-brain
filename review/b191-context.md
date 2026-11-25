# b191 context: the owner answers this batch implements

Three things are kept apart here. **Owner wording**: the answer source each line cites (sources/owner/...), with the question and option as the owner saw them. **Card context**: the question card at answer time (review/owner-questions.json at 159b8dcf), written by Claude and the reviewer, not the owner. **Orchestrator mapping**: what this batch should change, written by the orchestrator; it is guidance for finding the target, not the owner's words, and the verifiers judge every change against the owner source and the underlying source notes.

Answers outside this batch: theme-cite-gate (code, 0011823c), scope-of-decision-signoff (code, C1), strong-models-rarely-complete-injections (no change: already mixed).

## severity-exception-for-harness-trials
- Owner answer source: sources/owner/2026-11-25-answer-severity-exception-for-harness-trials-answered-3a505200b4db.md
- Owner wording: "Your production-loop ruling says one failure is a note and a second independent one earns a process trial. Should one credible high-consequence failure be enough?" -> b: "Add a severity exception: one credible failure at cost level A (irreversible) or B (compounding) starts containment and a trial at once; level C still waits for a second occurrence." (answered 2026-11-25T20:54:14.170Z, no note)
- Card context (not owner wording): Independent reviewer (Codex): waiting for recurrence prevents overfitting to ordinary incidents, but one credible irreversible or compounding failure should justify containment and a trial; requiring recurrence can be expensive. The decision agent declined to add this itself because the rule is your signed ruling (sources/owner/2026-11-19-production-loop.md). Bugs in harness code are already fixed on sight, and irreversible actions are already gated per action.
- Target: concepts/close-the-production-loop.md (not signed off)
- Orchestrator mapping (not owner wording): State the exception in the idea: one credible failure at cost level A (irreversible) or B (compounding) starts containment and a trial at once; level C still waits for a second independent occurrence. The statement may change (the idea is not signed); keep the owner ruling it cites (sources/owner/2026-11-19-production-loop.md) as its source. The decision improving-the-harness/1 Default was already updated by the orchestrator before the batch (outside b191).

## single-report-is-a-finding
- Owner answer source: sources/owner/2026-11-25-answer-single-report-is-a-finding-answered-c4473f015322.md
- Owner wording: "Is one reported failure (one user's reproduction in a changelog) an observed result?" -> a: "Yes, as a finding labelled 'reported observation, n=1, unverified', with unknown conditions stated." (answered 2026-11-25T20:53:42.181Z, no note)
- Card context (not owner wording): The same batch filed one single-report case as a finding and another as an unmeasured line. Both verifiers asked for one rule. Independent reviewer (Codex, not you): A with qualification — store it as 'reported observation, n=1, unverified', conditions unknown; classifying evidence and the bar for adopting a general rule are separate questions, and two reports are not automatically reliable.
- Target: concepts/grade-by-world-evidence.md, its b178 bound line from sources/repos/nicobailon__pi-subagents.md (log line 23064, note item 15)
- Orchestrator mapping (not owner wording): Decide from the pi-subagents note whether item 15 is one reported failure. If it is, file it as a finding (evidence) labelled "reported observation, n=1, unverified", keeping every condition the note gives and naming the ones it leaves out as unknown, attached to the idea it bears on, and remove the bound line it replaces. If the note shows it is not a reported failure (a design choice, not a failure someone reported), leave it and say why. PROCESS.md already states the rule (orchestrator, before the batch).

## limits-detail-same-item
- Owner answer source: sources/owner/2026-11-25-answer-limits-detail-same-item-answered-5275e6b93a79.md
- Owner wording: "Is a detail from an item's limits line part of the same item, or may it be filed separately?" -> a: "Same item: remove the second line." (answered 2026-11-25T20:53:57.710Z, no note)
- Card context (not owner wording): pi-warden item 16 is a finding; a detail from its limits (in 5 runs the agent edited the guard's config) was also added as a case-to-avoid line on guard-the-boundary-out-of-reach. PROCESS.md allows one outcome per item. Independent reviewer (Codex): A for this duplicate; in general distinct outcomes from one source may be stored separately as long as they are not counted as independent support.
- Target: concepts/guard-the-boundary-out-of-reach.md, Implementations line "sources/repos/DevMortimer__pi-warden.md: in 5 eval runs with model judgments off, the agent itself edited the guard's config to turn them on (the case to avoid)"
- Orchestrator mapping (not owner wording): Remove that line: the detail belongs to pi-warden item 16's finding (check that the finding's statement or Sources holds it; if not, add it there). The idea is signed off; only this Implementations line changes, never the statement.

## notes-and-word-cap
- Owner answer source: sources/owner/2026-11-25-answer-notes-and-word-cap-answered-7d3529c4ad7f.md
- Owner wording: "controls-follow-cost-level is at its 250-word cap because of your Notes, so new evidence cannot be added. What gives?" -> b: "Move the Notes to sources/owner/ and link them." (answered 2026-11-25T20:53:59.308Z, no note)
- Card context (not owner wording): Independent reviewer (Codex): prefer B — move the full ruling to a linked owner source and keep a short operative statement; unlimited exemptions undermine the reading budget.
- Target: concepts/controls-follow-cost-level.md, section "## Notes"
- Orchestrator mapping (not owner wording): Replace the Notes section with one line linking sources/owner/2026-11-25-controls-follow-cost-level-notes.md, which holds the Notes verbatim (the orchestrator copied them before the batch and checked every line). Keep a short operative statement only if the owner source supports it word for word; the signed statement is untouched.

## interrupt-mode-is-steer
- Owner answer source: sources/owner/2026-11-25-answer-interrupt-mode-is-steer-answered-a78835795993.md
- Owner wording: "Is Hermes's default "interrupt" mode (restart generation mid-turn) a steer at a safe point?" -> c: "A third mode, redirect: restart generation with completed work and reasoning preserved; running terminal work continues in the background. Record it as its own delivery semantics." (answered 2026-11-25T20:54:06.598Z, no note)
- Card context (not owner wording): Independent reviewer (Codex): neither answer is accurate as written. Interrupt is a distinct redirect: completed work and displayed reasoning are preserved and running terminal work continues in the background (source: sources/repos/NousResearch__hermes-agent.md item 19). Record its delivery semantics as a third mode.
- Target: concepts/busy-agent-input-steered-or-queued.md (not signed off); source sources/repos/NousResearch__hermes-agent.md item 19 (b181 log 23266 skipped it)
- Orchestrator mapping (not owner wording): Record Hermes's interrupt as its own delivery mode, redirect: generation restarts with completed work and reasoning kept, and running terminal work continues in the background. Use the hermes note for the facts and quote it.

## rerank-blend-not-a-signal
- Owner answer source: sources/owner/2026-11-25-answer-rerank-blend-not-a-signal-answered-0c1936bd6db3.md
- Owner wording: "Accept the rewording of hybrid-retrieval ("Measure the combination: an added signal can also lower results") with two findings behind it instead of three?" -> a: "Accept the rewording with the two remaining findings." (answered 2026-11-25T20:53:47.175Z, no note)
- Card context (not owner wording): One finding blends a reranker's order with the first-pass order, which is the technique position-aware-rerank-blend, not an independent signal; the fix moves it there. Two findings remain (graph expansion lowering BM25 recall; hybrid trailing bare vector on concepts). Independent reviewer (Codex): accept, with the two remaining findings (different projects); would also open the idea with 'Add signals when they improve the relevant task metric against the simpler baseline.'
- Target: concepts/hybrid-retrieval.md (signed off)
- Orchestrator mapping (not owner wording): Replace the statement with exactly the frozen after text of review/answer-applications.json (proposal hybrid-retrieval@b177), log it as refine with statement_before and statement_after, source the owner answer. No other change to the statement. The rerank-blend finding was already moved to position-aware-rerank-blend in f-b177; do not move anything else. Lint accepts the change only while the mapping is valid.
