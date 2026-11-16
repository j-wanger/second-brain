export const meta = {
  name: 'second-brain-scale-ingest',
  description: 'Ingest all remaining research notes into ~/second-brain: parallel extract, serial resolve, per-batch verify and fix',
  phases: [
    { title: 'Extract', detail: 'parallel readers write extract/<batch>/*.json' },
    { title: 'Resolve', detail: 'one resolver per batch, in order, writes the store' },
    { title: 'Verify', detail: 'independent verifier per batch, overlapping the next resolve' },
    { title: 'Fix', detail: 'apply verifier judgments before the batch after next' },
    { title: 'Clerk', detail: './sb batch open/close/fix (code does the commits)' },
  ],
}

const ROOT = '/Users/jwang/second-brain'
const BATCHES = []
for (let n = args.from; n <= args.to; n++) BATCHES.push({ id: 'b' + n, size: n === args.to ? args.lastSize : 16 })
const CHUNK = 8
const LOOKAHEAD = 3

const CLERK = { type: 'object', properties: { ok: { type: 'boolean' }, output: { type: 'string' } }, required: ['ok', 'output'] }
const RESOLVE = { type: 'object', properties: {
  report: { type: 'string', description: 'per source: actions taken and lint rounds; anything in the process that got in the way' },
  new_ideas: { type: 'integer' }, evidence_items: { type: 'integer' }, signed_off_reworded: { type: 'array', items: { type: 'string' } },
  store_gaps: { type: 'array', items: { type: 'string' } }, hub_proposals: { type: 'array', items: { type: 'string' } },
  lint_clean: { type: 'boolean' } }, required: ['report', 'new_ideas', 'evidence_items', 'signed_off_reworded', 'store_gaps', 'hub_proposals', 'lint_clean'] }
const VERDICTS = { type: 'object', properties: {
  correct: { type: 'integer' }, wrong: { type: 'integer' }, unclear: { type: 'integer' }, missed: { type: 'integer' },
  failures: { type: 'object', additionalProperties: { type: 'integer' } }, hubs_accepted: { type: 'array', items: { type: 'string' } },
  report: { type: 'string' } }, required: ['correct', 'wrong', 'unclear', 'missed', 'report'] }
const FIXED = { type: 'object', properties: {
  applied: { type: 'integer' }, not_applied: { type: 'array', items: { type: 'string' } },
  unclear_for_owner: { type: 'array', items: { type: 'string' } }, lint_clean: { type: 'boolean' }, report: { type: 'string' } },
  required: ['applied', 'not_applied', 'unclear_for_owner', 'lint_clean', 'report'] }

const clerk = (cmds, label) => agent(
  `Working directory ${ROOT}. Run these commands in order, exactly, from that directory, and stop at the first that exits non-zero:\n${cmds.map(c => '  ' + c).join('\n')}\nDo nothing else: no edits, no other git commands. Return ok=true only if every command exited 0, and output = the combined stdout/stderr (last 40 lines).`,
  { label, phase: 'Clerk', schema: CLERK, effort: 'low' })
const q = s => "'" + s.replace(/'/g, "'\\''") + "'"

// Extraction: started a few batches ahead, chunks of 8 notes per agent.
const extractions = new Map()
function startExtract(i) {
  if (i >= BATCHES.length || extractions.has(i)) return
  const b = BATCHES[i]
  const chunks = []
  for (let k = 0; k < b.size; k += CHUNK) chunks.push([k + 1, Math.min(k + CHUNK, b.size)])
  extractions.set(i, parallel(chunks.map((c, j) => () => agent(
    `You are an extractor for batch ${b.id}. Working directory ${ROOT}. Follow ${ROOT}/EXTRACT.md exactly. Your notes: sources ${c[0]} to ${c[1]} (1-based) of the entry with id "${b.id}" in ${ROOT}/runs/plan.json (paths relative to ~/na-na-research/).\nWrite each result to ${ROOT}/extract/${b.id}/<note file name>.json. Write nothing else anywhere; do not run git.`,
    { label: `extract ${b.id}.${j + 1}`, phase: 'Extract' }))))
}

const results = []
let verifying = null   // {i, promise}
let badStreak = 0
let stopReason = null

async function settle(v) {
  // verifier i finished; fixer applies its judgments; clerk commits
  const b = BATCHES[v.i]
  const vr = await v.promise
  if (!vr) { results[v.i].verify = null; log(`${b.id}: verifier failed; fixes skipped`); return }
  results[v.i].verify = vr
  const judged = vr.correct + vr.wrong + vr.unclear
  const rate = judged ? (vr.wrong + vr.missed) / judged : 0
  log(`${b.id} verified: ${vr.correct} ok / ${vr.wrong} wrong / ${vr.unclear} unclear, +${vr.missed} missed (bad rate ${rate.toFixed(2)})`)
  badStreak = rate > 0.3 ? badStreak + 1 : 0
  if (vr.wrong + vr.missed + (vr.hubs_accepted || []).length > 0) {
    const fx = await agent(
      `You apply verifier ${b.id}'s judgments. Working directory ${ROOT}. Follow ${ROOT}/FIX.md exactly for batch ${b.id} (log lines use batch "f-${b.id}"). Use ./sb log for log lines. Do not run git.`,
      { label: `fix ${b.id}`, phase: 'Fix', schema: FIXED })
    results[v.i].fix = fx
  }
  const c = await clerk([`./sb batch fix ${b.id} ${q('verifier ' + b.id + ': ' + (results[v.i].fix ? results[v.i].fix.applied + ' applied' : 'nothing to apply'))}`], `commit f-${b.id}`)
  if (!c || !c.ok) log(`f-${b.id} commit problem: ${c ? c.output.slice(-300) : 'clerk failed'}`)
}

for (let i = 0; i < BATCHES.length; i++) {
  const b = BATCHES[i]
  for (let k = i; k < i + LOOKAHEAD; k++) startExtract(k)
  if (budget.total && budget.remaining() < 400000) { stopReason = `token budget nearly spent before ${b.id}`; break }

  const op = await clerk([`./sb batch open ${b.id}`], `open ${b.id}`)
  if (!op || !op.ok) { stopReason = `could not open ${b.id}: ${op ? op.output.slice(-400) : 'clerk failed'}`; break }

  await extractions.get(i)
  results[i] = { batch: b.id }
  const r = await agent(
    `You are the resolver (ingest agent) for batch ${b.id}. Working directory ${ROOT}. Follow ${ROOT}/PROCESS.md exactly (v3: start from the extraction files in ${ROOT}/extract/${b.id}/; open a note when PROCESS says to). The batch manifest is runs/${b.id}.json; process its ${b.size} sources in order.\nEvery source needs at least one log line with batch "${b.id}" (a note with nothing in scope gets one "none" line). Run ./sb lint --agent after each source and finish with zero errors. Do not run git.`,
    { label: `resolve ${b.id}`, phase: 'Resolve', schema: RESOLVE })
  results[i].resolve = r

  let cl = await clerk([`./sb batch close ${b.id} ${q(r ? `${r.new_ideas} new ideas, ${r.evidence_items} evidence; reworded signed-off: ${r.signed_off_reworded.join(', ') || 'none'}; gaps: ${r.store_gaps.length}` : 'resolver failed')}`], `close ${b.id}`)
  if (cl && !/"lint_ok": true/.test(cl.output)) {
    await agent(`Working directory ${ROOT}. Batch ${b.id} was committed with lint errors:\n${cl.output.slice(-2500)}\nFix every error following ${ROOT}/PROCESS.md (missing log lines: process that source as PROCESS.md says). Run ./sb lint --batch ${b.id} until it reports 0 errors. Do not run git.`,
      { label: `repair ${b.id}`, phase: 'Resolve' })
    cl = await clerk([`./sb batch close ${b.id} ${q('after lint repair')}`], `reclose ${b.id}`)
    if (!cl || !/"lint_ok": true/.test(cl.output)) { stopReason = `${b.id} still has lint errors after one repair: ${cl ? cl.output.slice(-600) : ''}`; break }
  }
  results[i].commit = cl ? cl.output.slice(-200) : null
  log(`${b.id} ingested: ${r ? r.new_ideas + ' new ideas, ' + r.evidence_items + ' evidence, reworded ' + r.signed_off_reworded.length : 'resolver returned nothing'}`)

  // overlap: start verifier for this batch; settle the previous one (fix before the next resolve starts)
  const vNow = { i, promise: agent(
    `You are the verifier for batch ${b.id}. Working directory ${ROOT}. Follow ${ROOT}/VERIFY.md exactly for batch ${b.id}; the batch's commit range is from the manifest's start_commit to the commit whose message starts "${b.id}: ingest". Judge from files and notes, not from the log's description. Write only review/verify-${b.id}.jsonl. Do not run git commands that change anything.`,
    { label: `verify ${b.id}`, phase: 'Verify', schema: VERDICTS }) }
  if (verifying) await settle(verifying)
  verifying = vNow
  if (badStreak >= 2) { stopReason = `verifier found more than 30% wrong or missed in two batches running (last ${BATCHES[verifying.i - 1]?.id})`; break }
}
if (verifying) await settle(verifying)

const done = results.filter(Boolean)
const sum = k => done.reduce((a, x) => a + ((x.resolve && x.resolve[k]) || 0), 0)
return {
  stopReason, batchesDone: done.length, of: BATCHES.length,
  newIdeas: sum('new_ideas'), evidence: sum('evidence_items'),
  reworded: done.flatMap(x => (x.resolve && x.resolve.signed_off_reworded) || []),
  hubProposals: done.flatMap(x => (x.resolve && x.resolve.hub_proposals) || []),
  hubsAccepted: done.flatMap(x => (x.verify && x.verify.hubs_accepted) || []),
  verify: done.map(x => x.verify ? `${x.batch} ${x.verify.correct}/${x.verify.wrong}/${x.verify.unclear}+${x.verify.missed}` : `${x.batch} -`),
  unclearForOwner: done.flatMap(x => (x.fix && x.fix.unclear_for_owner) || []).slice(0, 80),
  storeGaps: done.flatMap(x => (x.resolve && x.resolve.store_gaps) || []).slice(0, 120),
}
