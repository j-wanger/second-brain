export const meta = {
  name: 'expand-ingest',
  description: 'Ingest expansion-wave batches b185 and b186: resolve, close, two verifiers each, merge, fix; one store writer at a time',
  phases: [
    { title: 'Resolve', detail: 'resolver per batch, closes its batch' },
    { title: 'Verify', detail: 'two independent verifiers per batch' },
    { title: 'Fix', detail: 'merge verdicts, fix, commit via ./sb batch fix' },
  ],
}
const ROOT = '/Users/jwang/second-brain'
const OUT = { type: 'object', properties: { report: { type: 'string' }, new_ideas: { type: 'array', items: { type: 'string' } }, commit: { type: 'string' }, lint_ok: { type: 'boolean' } }, required: ['report', 'new_ideas', 'commit', 'lint_ok'] }
const VOUT = { type: 'object', properties: { counts: { type: 'string' }, report: { type: 'string' } }, required: ['counts', 'report'] }
const WEB = `These sources are web source notes (sources/web/*.md), one per web page, from a research wave into five areas the owner added to the store's scope: agentic coding, agent swarms (multi-agent), loop engineering, agentic UI, and UX of review surfaces (how agent work is shown to the person overseeing it). Every quote was re-fetched from the page by an independent checker and confirmed verbatim, and every heading was claim-checked for scope; the page is not available offline, so the note is the source. Cite source lines from the note as usual. Each item's "decision" field names the existing decision it bears on and how (supports / against / condition / mechanism / new-idea), or "new: <proposed idea>" when the researcher found no idea for it. For "new:" items, create a new idea only under PROCESS.md's admission rules (two independent sources, or hold it with a store_gap naming the proposed idea); items about the review surface (agentic UI, UX) may have no existing home: hold those with a store_gap that says "review surface" rather than stretching an idea, since a theme for them is being drafted.`
const resolvePrompt = B => `You are the resolver (ingest agent) for batch ${B} in the main store, working directory ${ROOT}. Follow PROCESS.md exactly. Extraction files: extract/${B}/ (one per source); manifest runs/${B}.json; process its sources in order; every source needs at least one log line with batch "${B}".
${WEB} Use the decision field to find the right idea or technique (read the decision file and its ideas), but decide by PROCESS.md: a condition under which a Default changes is usually a bound or mixed evidence on the idea that states the Default; a mechanism is a technique; a measured result is its own finding.
Lessons from this week's verifiers: if the same source already has a line on the target, extend it or skip; an instance goes first to a checked technique that names the mechanism, then the parent idea; a finding's name AND statement keep every scope qualifier the source gives (model, task set, runs, product) and every hedge ("can", "in our setting"); a caveat names which number it hedges; a result comparing two versions credits every change between them; never attach an item that fits only by widening an idea's scope: hold it with a store_gap.
If you create a new idea, list its slug in new_ideas (do not edit decisions/; the orchestrator places it). Run ./sb lint --agent after each source; finish with zero errors in store paths (errors in review/, site/, INDEX.md and decisions/ are generated files, not yours). Do not run git and do not edit scripts/, site/ or review/. When done, run: ./sb batch close ${B} "<one-line report: counts of findings, extensions, lines, holds, new ideas>" and return its "commit" and "lint_ok" from the JSON it prints. report: counts and judgement calls a verifier may question.`
const verifyPrompt = (B, k) => `You are the verifier for batch ${B}. Working directory ${ROOT}. Follow VERIFY.md exactly for batch ${B}. Find the batch's own ingest commit with: git log --format='%h %s' | grep '${B}: ingest' | head -1; judge by \`git show <that commit>\` and read files as of it. ${WEB} Judge against the note (do not fetch the web). Check finding names as well as statements for dropped scope qualifiers and hedges. Cite log_line as the line number in log.jsonl now. Write only review/verify-${B}.${k}.jsonl (JSON lines as VERIFY.md describes). Do not run git commands that change anything. counts: "correct/wrong/unclear".`
const fixPrompt = B => `You are the fix agent for batch ${B} in the main store, working directory ${ROOT}. First run: ./sb batch vmerge ${B}. Then follow FIX.md exactly over review/verify-${B}.jsonl (merged; wrong if either run said wrong; reasoning in verify-${B}.1.jsonl and .2.jsonl): fix every "wrong", log with batch "f-${B}" via ./sb log; settle "unclear" ones a source read can settle (the source is the web note in sources/web/; do not fetch the web); leave owner rulings and say why. Run ./sb lint and finish with zero errors. Do not run git and do not edit scripts/, site/ or review/ except what FIX.md says. Then run: ./sb batch fix ${B} "<one-line report>" and return its "commit" and "lint_ok". new_ideas: any idea you created (usually none). report: each non-correct verdict and what you did; anything for the owner.`

phase('Resolve')
const r183 = await agent(resolvePrompt('b185'), { label: 'resolve b185', phase: 'Resolve', schema: OUT })
log(`b185 resolved: ${r183 ? r183.commit + ' lint ' + r183.lint_ok : 'failed'}`)
const [r184, v183a, v183b] = await parallel([
  () => agent(resolvePrompt('b186'), { label: 'resolve b186', phase: 'Resolve', schema: OUT }),
  () => agent(verifyPrompt('b185', 1), { label: 'verify b185 #1', phase: 'Verify', schema: VOUT }),
  () => agent(verifyPrompt('b185', 2), { label: 'verify b185 #2', phase: 'Verify', schema: VOUT }),
])
log(`b186 resolved: ${r184 ? r184.commit + ' lint ' + r184.lint_ok : 'failed'}; b185 verdicts ${v183a && v183a.counts} / ${v183b && v183b.counts}`)
phase('Fix')
const [f183, v184a, v184b] = await parallel([
  () => agent(fixPrompt('b185'), { label: 'fix b185', phase: 'Fix', schema: OUT }),
  () => agent(verifyPrompt('b186', 1), { label: 'verify b186 #1', phase: 'Verify', schema: VOUT }),
  () => agent(verifyPrompt('b186', 2), { label: 'verify b186 #2', phase: 'Verify', schema: VOUT }),
])
const f184 = await agent(fixPrompt('b186'), { label: 'fix b186', phase: 'Fix', schema: OUT })
return { r183, r184, v183: [v183a, v183b], v184: [v184a, v184b], f183, f184 }
