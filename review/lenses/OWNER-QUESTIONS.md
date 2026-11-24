# Owner questions from the lens passes (for after the vacation; nothing waits on them)

Collected 2026-11-23. Each is a ruling the process needs; until then the items stay as filed and the verifiers' "unclear" verdicts stay open (`./sb fixgap <batch>`).

1. **Is one reported reproduction an observed result?** (b178, log 23064 vs 23065.) A changelog says tasks failed in one user's reproduction. PROCESS.md step 2 makes an observed outcome a finding; the same batch filed one single-report case as an evidence- finding (planning-with-files) and another as an unmeasured bound line (pi-subagents). Options: (a) any reported observed failure is a finding, its limits saying "one report"; (b) a single report is an unmeasured case (bound or case-to-avoid line) until a second report or a measurement. Both verifiers asked for one rule.
2. **Should a shared agent's actions run with the asker's authority, not only its reads?** (b178, log 23068, store_gap.) OpenClaw replaced implicit admin scopes on agent tool calls with least-privilege scopes after a reported privilege escalation. `agent-reads-with-askers-access` covers reads only; the line sits there as a case to avoid. Options: widen that idea's statement (a signed-off rewording, your decision), add a new idea (needs two sources), or move the line off.
3. **Rewording proposal `hybrid-retrieval@b177`** (in the Atlas reading queue): three new findings show a combined retrieval signal doing worse than a single one; the proposal adds "Measure the combination: an added signal can also lower results." One of the two b177 verifiers (the merge counts it wrong) judged one of the three (`rrf-of-reranker-and-first-pass-lowered-recall`) misplaced: it blends a reranker's order with the first-pass order, which is the technique `position-aware-rerank-blend`, not an independent signal; the fix moves it there. Two findings remain behind the proposal (graph expansion lowering BM25 recall; hybrid trailing bare vector on concepts).
4. **Does "strong models rarely completed injections" limit defending by construction?** (b177, log 23073, `frontier-reference-near-zero-injection-completion`, filed as mixed.) If not a limit, it becomes evidence+.
5. **Is a detail from an item's limits line "the same item"?** (b177, log 23076.) pi-warden item 16 is stored as a finding; a detail from its limits (in 5 runs the agent edited the guard's config) was also added as a case-to-avoid line on `guard-the-boundary-out-of-reach`. PROCESS.md allows one outcome per item. The line is left in place.

Process changes the b177 verifiers suggested: check a finding's *name* against the source, not only its statement (3 of 5 wrongs were names); a limits caveat names which number it hedges; lint rejects an attach whose store_gap says no idea covers it.

Process changes the b178 verifiers suggested (not applied; PROCESS.md changes are a harness change and go through the usual audit):
- Before any refine, if the same repository already has a line on the target item, extend that line (or skip) rather than add a second.
- An instance goes first to a checked technique whose statement already names the mechanism, and only then to the parent idea.
- A refine may not attach an instance that fits only by widening the idea's scope (reads to actions); log a hold instead.

## From the coverage wave (b181, b182; 2026-11-24)
6. **`controls-follow-cost-level` is at its 250-word cap** because of its owner-decided Notes, so a clear instance (a six-rung autonomy ladder, b182 log 23357) and `choose-the-work-mode` lines could not be added. Move or trim the Notes, or exempt them from the cap.
7. **`themes/agent-memory.md` (agreed) blocks evidence on `write-provenance-gate`**: lint requires the theme to cite one of the idea's supporting findings before more support attaches; the ASB memory-poisoning numbers (b182 log 23347) are held on this. Editing the theme resets its sign-off.
8. **Does naming plan decisions by their effect count as "top-down"?** (b182 log 23321-23322, `effect-naming-cut-mechanism-items-in-plan-summary` on `plans-open-top-down`.)
9. **Is Hermes's default "interrupt" mode (restart generation mid-turn) a steer at a safe point?** (b181 unclear, `busy-agent-input-steered-or-queued`.)
10. **New idea `check-difficulty-labels-against-outcomes`** (b182, two independent sources) joins the reading queue; placed under decision evaluation/9.
11. **b182 manifest amended after close** with one already-ingested note the resolver cited as a second source (recorded in runs/b182.json "amended").
