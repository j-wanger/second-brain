export const meta = {
  name: 'ingest-one',
  description: 'Ingest one preregistered batch: resolve and close, two independent verifiers, merge, fix, final-state check. args: {batch, sources}',
  phases: [{ title: 'Resolve' }, { title: 'Verify' }, { title: 'Fix' }, { title: 'Final' }],
}
// SUCCESS IS NOT DECIDED HERE. Agent results (commit, lint_ok) are self-reports. The orchestrator must run
// ./sb batch audit <B> after this workflow returns and treat the batch as done only if that audit exits 0.
// This script stops early (ok:false, stopReason) when a required agent returns nothing or reports failure.
const ROOT = '/Users/jwang/second-brain'
const B = args.batch
const SRC = args.sources
const OUT = { type: 'object', properties: { report: { type: 'string' }, new_ideas: { type: 'array', items: { type: 'string' } }, packets: { type: 'array', items: { type: 'string' } }, commit: { type: 'string' }, snapshot: { type: 'string' }, final_snapshot: { type: 'string' }, obligations: { type: 'number' }, lint_ok: { type: 'boolean' } }, required: ['report', 'new_ideas', 'commit', 'lint_ok'] }
const VOUT = { type: 'object', properties: { counts: { type: 'string' }, report: { type: 'string' } }, required: ['counts', 'report'] }
phase('Resolve')
// resume (args.resume_snapshot): continue a batch whose resolver already closed it and whose target the orchestrator then
// amended and retargeted (./sb batch retarget, recorded in runs/<B>.json amendments). The resolver is not re-run; the
// verifiers judge exactly this pinned snapshot, which must equal review/targets/<B>.json (vmerge and audit check it).
const RESUME = args.resume_snapshot
const r = RESUME ? { snapshot: RESUME, commit: RESUME, lint_ok: true, new_ideas: [], packets: [], report: 'resumed at the amended pinned target; resolver not re-run' } : await agent(`You are the resolver (ingest agent) for batch ${B} in the main store, working directory ${ROOT}. Follow PROCESS.md exactly. Extraction files: extract/${B}/ (one per source); manifest runs/${B}.json; process its sources in order; every source needs at least one log line with batch "${B}".
${SRC} Decide by PROCESS.md: a condition under which a rule changes is usually a bound or mixed evidence on the idea that states it; a mechanism is a technique; a measured result is its own finding.
Lessons from this week's verifiers: a finding's name AND statement keep every scope qualifier the source gives (model, task set, runs, product) and every hedge ("can", "in our setting"); names were the most common error; a caveat names which number it hedges; never attach an item that fits only by widening an idea's scope: hold it with a store_gap.
If you create a new idea, list its slug in new_ideas (do not edit decisions/; the orchestrator places it). Run ./sb lint --agent after each source; finish with zero errors in store paths. Do not run git and do not edit scripts/, site/, decisions/ or review/. When done, run: ./sb batch close ${B} "<one-line report>", then ./sb batch retrieval ${B} (retrieval packets at the pinned target), and return close's commit, its snapshot (the full hash it prints), lint_ok, and the packet names retrieval printed in packets. report: counts and judgement calls a verifier may question.`, { label: `resolve ${B}`, phase: 'Resolve', schema: OUT })
if (!r) return { ok: false, stopReason: 'resolver returned nothing', resolve: r }
if (!r.lint_ok || !r.commit) return { ok: false, stopReason: 'resolver reported lint failure or no commit', resolve: r }
phase('Verify')
// revision binding (snapshot-v1): the verifiers judge the exact commit ./sb batch close reported; vmerge and audit check it by content
const SNAP = r.snapshot
if (!SNAP || !/^[0-9a-f]{40}$/.test(SNAP)) return { ok: false, stopReason: 'resolver did not return the full snapshot hash from ./sb batch close', resolve: r }
// new ideas need one home decision each (PROCESS step 5); that placement is the orchestrator's, by hand, and is not automated
// here: stop before verification, so the verifiers never judge a target whose new ideas are unplaced
if ((r.new_ideas || []).length) return { ok: false, status: 'needs-placement', new_ideas: r.new_ideas, resolve: r,
  next: `file each new idea in one decision (decisions/<theme>/<n>.md ideas or loose, or decisions/loose.md with the reason), run ./sb decisions check, commit, then ./sb batch retarget ${B} <that commit> "home decisions for new ideas" and ./sb batch retrieval ${B}, and run the verify stage on the new target` }
const vp = k => `You are the verifier for batch ${B}. Working directory ${ROOT}. Follow VERIFY.md exactly for batch ${B}. Judge commit ${SNAP}: git show ${SNAP}, and read files as of it (git show ${SNAP}:<path>). Put "snapshot": "${SNAP}" (this full hash, unchanged) on every line you write; for the attachment and duplicate lens, the find output and candidate text at this commit are supplied in review/retrieval/${B}/ (one packet per item; run ./sb find yourself only if you can, at this commit); apply the decision-fit lens to every material line and add its fit object (decision, item, verdict, scope_unchanged, why); vmerge refuses lines that name no commit or a different one. ${SRC} Judge against the source notes; do not fetch the web. Check finding names as well as statements for dropped scope qualifiers and hedges. Cite log_line as the line number in log.jsonl now. Write only review/verify-${B}.${k}.jsonl. Do not run git commands that change anything. counts: "correct/wrong/unclear".`
const [v1, v2] = await parallel([() => agent(vp(1), { label: `verify ${B} #1`, phase: 'Verify', schema: VOUT }), () => agent(vp(2), { label: `verify ${B} #2`, phase: 'Verify', schema: VOUT })])
if (!v1 || !v2) return { ok: false, stopReason: `verifier run(s) returned nothing: ${[!v1 && 1, !v2 && 2].filter(Boolean).join(', ')}`, resolve: r, verify: [v1, v2] }
phase('Fix')
const f = await agent(`You are the fix agent for batch ${B} in the main store, working directory ${ROOT}. First run: ./sb batch vmerge ${B}. Then follow FIX.md exactly over review/verify-${B}.jsonl: fix every "wrong", log with batch "f-${B}" via ./sb log; settle "unclear" ones a source read can settle (sources are notes in sources/; do not fetch the web); leave owner rulings and say why. Run ./sb lint and finish with zero errors. Do not run git; do not edit scripts/, site/ or decisions/. Then run: ./sb batch fix ${B} "<one-line report>" and return its commit, lint_ok, and from its output final_snapshot and obligations (a number). new_ideas: any idea you created (usually none).`, { label: `fix ${B}`, phase: 'Fix', schema: OUT })
if (!f) return { ok: false, stopReason: 'fix agent returned nothing', resolve: r, verify: [v1, v2], fix: f }
if (!f.lint_ok || !f.commit) return { ok: false, stopReason: 'fix agent reported lint failure or no commit', resolve: r, verify: [v1, v2], fix: f }
// final-state check: a separate verifier judges the repaired state at the final target batch fix pinned (VERIFY.md)
const FIN = f.final_snapshot
if (!FIN || !/^[0-9a-f]{40}$/.test(FIN)) return { ok: false, stopReason: 'fix agent did not return the full final_snapshot from ./sb batch fix', resolve: r, verify: [v1, v2], fix: f }
let fin = null
if (Number(f.obligations) > 0) {
  phase('Final')
  fin = await agent(`You are the final-state verifier for batch ${B}. Working directory ${ROOT}. Follow the section "Final-state check" of VERIFY.md exactly. The final target is ${FIN}; its obligations are in review/targets/${B}.final.json. Judge every obligation as of ${FIN} (git show ${FIN}:<path>), with the batch's f-${B} lines in log.jsonl and the source notes in sources/ (do not fetch the web). Put "snapshot": "${FIN}" on every line. Write only review/verify-${B}.final.jsonl. Do not run git commands that change anything. counts: "resolved/not_resolved/unclear".`, { label: `final ${B}`, phase: 'Final', schema: VOUT })
  if (!fin) return { ok: false, stopReason: 'final-state verifier returned nothing', resolve: r, verify: [v1, v2], fix: f }
}
return { ok: false, status: 'pending-audit', next: `./sb batch audit ${B}`, resolve: r, verify: [v1, v2], fix: f, final: fin }
