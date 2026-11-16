export const meta = {
  name: 'second-brain-lanes-ingest',
  description: 'Ingest remaining research notes in parallel lanes (git worktrees), merged per round, verified and fixed one round behind',
  phases: [
    { title: 'Extract', detail: 'parallel readers write extract/<batch>/*.json, one round ahead' },
    { title: 'Resolve', detail: '4 resolvers per round, each in its own worktree' },
    { title: 'Verify', detail: 'verifiers for the previous round, in the main tree, read-only' },
    { title: 'Fix', detail: 'one fixer per round in its own worktree' },
    { title: 'Merge', detail: 'code merges lanes; a merge agent repairs overlaps and lint errors' },
    { title: 'Clerk', detail: './sb batch lane/open/close/merge/commit (code does git)' },
  ],
}

const ROOT = '/Users/jwang/second-brain'
const LANES_DIR = '/Users/jwang/second-brain-lanes'
const LANES = 4
const CHUNK = 8
const ids = []
for (let n = args.from; n <= args.to; n++) ids.push({ id: 'b' + n, size: n === 85 ? 5 : 16 })
const rounds = []
for (let k = 0; k < ids.length; k += LANES) rounds.push(ids.slice(k, k + LANES))

const CLERK = { type: 'object', properties: { ok: { type: 'boolean' }, output: { type: 'string' } }, required: ['ok', 'output'] }
const RESOLVE = { type: 'object', properties: {
  report: { type: 'string' }, new_ideas: { type: 'integer' }, evidence_items: { type: 'integer' },
  signed_off_reworded: { type: 'array', items: { type: 'string' } }, store_gaps: { type: 'array', items: { type: 'string' } },
  hub_proposals: { type: 'array', items: { type: 'string' } }, lint_clean: { type: 'boolean' } },
  required: ['report', 'new_ideas', 'evidence_items', 'signed_off_reworded', 'store_gaps', 'hub_proposals', 'lint_clean'] }
const VERDICTS = { type: 'object', properties: {
  correct: { type: 'integer' }, wrong: { type: 'integer' }, unclear: { type: 'integer' }, missed: { type: 'integer' },
  hubs_accepted: { type: 'array', items: { type: 'string' } }, report: { type: 'string' } },
  required: ['correct', 'wrong', 'unclear', 'missed', 'report'] }
const FIXED = { type: 'object', properties: {
  applied: { type: 'integer' }, not_applied: { type: 'array', items: { type: 'string' } },
  unclear_for_owner: { type: 'array', items: { type: 'string' } }, lint_clean: { type: 'boolean' }, report: { type: 'string' } },
  required: ['applied', 'not_applied', 'unclear_for_owner', 'lint_clean', 'report'] }

const q = s => "'" + String(s).replace(/'/g, "'\\''") + "'"
const clerk = (dir, cmds, label) => agent(
  `Run these commands in order, exactly, each from the directory ${dir}, and stop at the first that exits non-zero:\n${cmds.map(c => '  cd ' + dir + ' && ' + c).join('\n')}\nDo nothing else: no edits, no other git commands. The shell is zsh: check each exit code with $? right after the command. Return ok=true only if every command exited 0, and output = the commands' raw stdout and stderr copied verbatim (last 60 lines), with no summary or commentary.`,
  { label, phase: 'Clerk', schema: CLERK, effort: 'low' })
const lintOk = c => c && c.ok && /"lint_ok": true/.test(c.output)

const extractions = new Map()
function startExtract(b) {
  if (!b || extractions.has(b.id)) return
  const chunks = []
  for (let k = 0; k < b.size; k += CHUNK) chunks.push([k + 1, Math.min(k + CHUNK, b.size)])
  extractions.set(b.id, parallel(chunks.map((c, j) => () => agent(
    `You are an extractor for batch ${b.id}. Working directory ${ROOT}. Follow ${ROOT}/EXTRACT.md exactly. Your notes: sources ${c[0]} to ${c[1]} (1-based) of the entry with id "${b.id}" in ${ROOT}/runs/plan.json (paths relative to ~/na-na-research/). Skip a note whose ${ROOT}/extract/${b.id}/<note file name>.json already exists and parses as JSON with an "items" list. Write each result to ${ROOT}/extract/${b.id}/<note file name>.json. Write nothing else anywhere; do not run git.`,
    { label: `extract ${b.id}.${j + 1}`, phase: 'Extract' }))))
}

const verifier = id => agent(
  `You are the verifier for batch ${id}. Working directory ${ROOT}. Follow ${ROOT}/VERIFY.md exactly for batch ${id}. The batch's commit range: from the start_commit in runs/${id}.json to the commit whose subject starts "${id}: ingest" (find it with git log --all --format='%H %s'). Judge from files and notes, not from the log's description. Cite log_line as the line number in ${ROOT}/log.jsonl now. Write only ${ROOT}/review/verify-${id}.jsonl. Do not run git commands that change anything.`,
  { label: `verify ${id}`, phase: 'Verify', schema: VERDICTS })

const out = { rounds: [], stopReason: null }
let pending = args.pending || []
let badStreak = 0

for (let r = 0; r < rounds.length; r++) {
  const R = rounds[r]
  R.forEach(startExtract); (rounds[r + 1] || []).forEach(startExtract)
  const fixName = pending.length ? 'fix-' + R[0].id : null
  const mk = await clerk(ROOT, [...R.map(b => `./sb batch lane ${b.id} ${b.id}`), ...(fixName ? [`./sb batch lane ${fixName}`] : [])], `lanes ${R[0].id}..`)
  if (!mk || !mk.ok) { out.stopReason = `could not create lanes for round ${r}: ${mk ? mk.output.slice(-500) : 'clerk failed'}`; break }
  const rec = { batches: R.map(b => b.id), resolve: {}, verify: {}, fix: null }

  const lanes = R.map(b => (async () => {
    const wt = `${LANES_DIR}/${b.id}`
    await extractions.get(b.id)
    const res = await agent(
      `You are the resolver (ingest agent) for batch ${b.id}. Your working directory is the git worktree ${wt}: run every ./sb command there and edit only files there. Follow ${wt}/PROCESS.md exactly (v3). The extraction files are in ${ROOT}/extract/${b.id}/ (read them there). The manifest is ${wt}/runs/${b.id}.json; process its sources in order. Every source needs at least one log line with batch "${b.id}". Run ./sb lint --agent after each source and finish with zero errors. Do not run git. Other resolvers work on other batches in parallel in their own worktrees; their items reach your store only after this round.`,
      { label: `resolve ${b.id}`, phase: 'Resolve', schema: RESOLVE })
    rec.resolve[b.id] = res
    let cl = await clerk(wt, [`./sb batch close ${b.id} ${q(res ? `${res.new_ideas} new ideas, ${res.evidence_items} evidence; reworded signed-off: ${res.signed_off_reworded.join(', ') || 'none'}` : 'resolver failed')}`], `close ${b.id}`)
    if (!lintOk(cl)) {
      await agent(`Working directory: the git worktree ${wt}. Batch ${b.id} was committed with lint errors:\n${cl ? cl.output.slice(-2500) : ''}\nFix every error following ${wt}/PROCESS.md (a source with no log line: process it as PROCESS.md says; extractions are in ${ROOT}/extract/${b.id}/). Run ./sb lint --batch ${b.id} there until it reports 0 errors. Do not run git.`,
        { label: `repair ${b.id}`, phase: 'Resolve' })
      cl = await clerk(wt, [`./sb batch close ${b.id} ${q('after lint repair')}`], `reclose ${b.id}`)
    }
    return lintOk(cl) ? b.id : null
  })())

  const fixLane = fixName ? (async () => {
    const vs = await parallel(pending.map(id => () => verifier(id)))
    let work = 0
    pending.forEach((id, k) => { const v = vs[k]; rec.verify[id] = v; if (v) work += v.wrong + v.missed + (v.hubs_accepted || []).length })
    if (!work) return fixName
    const wt = `${LANES_DIR}/${fixName}`
    rec.fix = await agent(
      `You apply verifier judgments for batches ${pending.join(', ')}. Your working directory is the git worktree ${wt}: run every ./sb command there and edit only files there. Follow ${wt}/FIX.md exactly, once per batch, reading each verifier file from ${ROOT}/review/verify-<batch>.jsonl (log lines use batch "f-<batch>"). Log-line numbers in those files refer to ${ROOT}/log.jsonl, whose lines your worktree also holds at the same numbers. Use ./sb log. Do not run git.`,
      { label: `fix ${pending.join(',')}`, phase: 'Fix', schema: FIXED })
    const c = await clerk(wt, [`./sb batch commit ${q('verifier fixes for ' + pending.join(', '))}`], `commit ${fixName}`)
    return c && c.ok ? fixName : null
  })() : null

  const done = (await Promise.all(lanes)).filter(Boolean)
  const fixDone = fixLane ? await fixLane : null
  const toMerge = [...done, ...(fixDone ? [fixDone] : [])]
  const failedLanes = R.map(b => b.id).filter(id => !done.includes(id))

  const mg = await clerk(ROOT, [`./sb batch merge ${toMerge.join(' ')}`], `merge ${R[0].id}..`)
  const ran = !!(mg && /"merged": \[/.test(mg.output))
  const mergeFailed = !ran || /"failed": \[\s*\{/.test(mg.output)
  let mergeOk = ran && /"lint_ok": true/.test(mg.output)
  const overlap = ran && /"overlap": \{[^}]/.test(mg.output)
  if (ran && (!mergeOk || overlap)) {
    await agent(
      `Working directory ${ROOT} (the main store). Parallel lanes for batches ${done.join(', ')} were just merged with a union merge. The merge report:\n${mg.output.slice(-3500)}\n0. Body caps: union merges push files over the caps. For each over-cap file follow PROCESS.md "Limits": keep the 8 most distinct Implementations lines and replace the rest with one count line ("+N more like these: <short names>"); for evidence over 150 words shorten and merge Sources lines. Never change a statement. Add a History line "- 2026-11-16 m-${R[0].id}: trimmed after merging parallel lanes" and log one "move" line per file with batch "m-${R[0].id}".\n1. For each file listed under "overlap", read it and repair merge damage: a file added by two lanes (status A in both) holds two items mixed together; keep one item with both lanes' Sources and History lines, or split into two files if they are different findings. Lines appended by both lanes to the same section are fine.\n2. Run ./sb find for every idea and evidence item created in this round's batches (log.jsonl lines with batch ${done.map(d => '"' + d + '"').join(' or ')} and action new or partial) and merge true duplicates across lanes as PROCESS.md says for merge (log with batch "m-${R[0].id}", use ./sb log).\n3. Run ./sb index, then ./sb lint, and fix every error.\nFollow ${ROOT}/PROCESS.md rules (append-only History and log). Do not run git.`,
      { label: `merge-repair ${R[0].id}..`, phase: 'Merge' })
    const c = await clerk(ROOT, [`./sb batch commit ${q('m-' + R[0].id + ': merge repair and cross-lane dedup')}`], `commit m-${R[0].id}`)
    mergeOk = lintOk(c)
  }
  rec.merged = mg ? mg.output.slice(-300) : null
  out.rounds.push(rec)
  for (const id of Object.keys(rec.verify)) {
    const v = rec.verify[id]; if (!v) continue
    const judged = v.correct + v.wrong + v.unclear, rate = judged ? (v.wrong + v.missed) / judged : 0
    log(`${id} verified: ${v.correct}/${v.wrong}/${v.unclear} +${v.missed} (bad ${rate.toFixed(2)})`)
    badStreak = rate > 0.3 ? badStreak + 1 : 0
  }
  log(`round ${r + 1}/${rounds.length}: merged ${toMerge.join(', ')}${failedLanes.length ? '; FAILED ' + failedLanes.join(', ') : ''}${mergeOk ? '' : '; lint not clean after merge'}`)
  if (mergeFailed) { out.stopReason = `merge failed: ${mg ? mg.output.slice(-800) : 'clerk failed'}`; break }
  if (!mergeOk) { out.stopReason = `lint errors remain after merge repair in round ${r + 1}`; break }
  if (failedLanes.length) { out.stopReason = `lanes ${failedLanes.join(', ')} could not reach clean lint; not merged (worktrees kept)`; break }
  if (badStreak >= 2) { out.stopReason = 'verifier bad rate above 0.3 twice running'; break }
  pending = done
}

// last round's verification and fixes, in the main tree
if (!out.stopReason && pending.length) {
  const vs = await parallel(pending.map(id => () => verifier(id)))
  const last = { batches: [], verify: {}, fix: null }
  pending.forEach((id, k) => last.verify[id] = vs[k])
  last.fix = await agent(
    `You apply verifier judgments for batches ${pending.join(', ')}. Working directory ${ROOT}. Follow ${ROOT}/FIX.md exactly, once per batch (log lines use batch "f-<batch>"). Use ./sb log. Do not run git.`,
    { label: `fix ${pending.join(',')}`, phase: 'Fix', schema: FIXED })
  await clerk(ROOT, [`./sb batch commit ${q('verifier fixes for ' + pending.join(', '))}`], 'commit final fixes')
  out.rounds.push(last)
}

const all = out.rounds
return {
  stopReason: out.stopReason, rounds: all.length,
  newIdeas: all.reduce((a, r) => a + Object.values(r.resolve || {}).reduce((s, x) => s + ((x && x.new_ideas) || 0), 0), 0),
  evidence: all.reduce((a, r) => a + Object.values(r.resolve || {}).reduce((s, x) => s + ((x && x.evidence_items) || 0), 0), 0),
  reworded: all.flatMap(r => Object.values(r.resolve || {}).flatMap(x => (x && x.signed_off_reworded) || [])),
  hubProposals: all.flatMap(r => Object.values(r.resolve || {}).flatMap(x => (x && x.hub_proposals) || [])),
  hubsAccepted: all.flatMap(r => Object.values(r.verify || {}).flatMap(v => (v && v.hubs_accepted) || [])),
  verify: all.flatMap(r => Object.entries(r.verify || {}).map(([id, v]) => v ? `${id} ${v.correct}/${v.wrong}/${v.unclear}+${v.missed}` : `${id} -`)),
  unclearForOwner: all.flatMap(r => (r.fix && r.fix.unclear_for_owner) || []).slice(0, 100),
}
