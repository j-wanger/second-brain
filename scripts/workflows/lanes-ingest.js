export const meta = {
  name: 'second-brain-lanes-ingest',
  description: 'Ingest remaining research notes in parallel lanes (git worktrees), merged per round; batches, fixes and merge repairs verified one round behind',
  phases: [
    { title: 'Extract', detail: 'parallel readers write extract/<batch>/*.json, one round ahead' },
    { title: 'Resolve', detail: '4 resolvers per round, each in its own worktree' },
    { title: 'Verify', detail: 'verifiers for the previous round (batches, fix commit, merge repair), read-only' },
    { title: 'Fix', detail: 'one fixer per round in its own worktree' },
    { title: 'Merge', detail: 'code merges lanes; a merge agent repairs overlaps, duplicates and lint errors' },
    { title: 'Clerk', detail: 'sb batch commands; code does git and every gate' },
  ],
}
// v2 (audit s3): gates read exit codes, not agent prose; lanes are closed by main's tools; verifier counts come from
// the verify files (./sb batch vcount); fix and merge-repair commits are verified like batches; each round's
// diagnoses are written to review/rounds.jsonl; a token budget guard; a dead verifier stops the run.
// v4: two independent verifier runs per item, merged by code (wrong if either says wrong); a single run caught ~7/10 planted errors.
// v5 (Codex review, 2026-11-24): NOT the path in use (main-mode ingest is review/workflows/ingest-one.js; git worktree
// add fails in the sandbox). Clerk results are agent-transcribed: an agent runs the commands and copies their output,
// so ok/commit/lint values here are reports, not facts; re-check every batch with ./sb batch audit <B> (trusted runner)
// before trusting them. A verifier pair is dead when either run is missing; fix lanes commit with ./sb batch fix (fixgap
// completeness and changed-since-judged checks), reading main's verifier files via SB_VERIFY_DIR; the final round stops
// with a stopReason when any required agent or clerk returned nothing or failed.
// v3: each round starts by pulling the owner's sign-offs and proposal decisions from the Atlas; accepted proposals are applied by code.

const ROOT = '/Users/jwang/second-brain'
const LANES_DIR = '/Users/jwang/second-brain-lanes'
const LANES = 4
const CHUNK = 8
const PY = `uv run -q --offline --with pyyaml python ${ROOT}/scripts/batch.py`
const ids = Object.keys(args.sizes).sort((a, b) => +a.slice(1) - +b.slice(1)).map(id => ({ id, size: args.sizes[id] }))
const rounds = []
for (let k = 0; k < ids.length; k += LANES) rounds.push(ids.slice(k, k + LANES))

const CLERK = { type: 'object', properties: { ok: { type: 'boolean' }, output: { type: 'string' } }, required: ['ok', 'output'] }
const RESOLVE = { type: 'object', properties: {
  report: { type: 'string' }, new_ideas: { type: 'integer' }, evidence_items: { type: 'integer' },
  signed_off_reworded: { type: 'array', items: { type: 'string' } }, store_gaps: { type: 'array', items: { type: 'string' } },
  hub_proposals: { type: 'array', items: { type: 'string' } }, lint_clean: { type: 'boolean' } },
  required: ['report', 'new_ideas', 'evidence_items', 'signed_off_reworded', 'store_gaps', 'hub_proposals', 'lint_clean'] }
const VREPORT = { type: 'object', properties: { report: { type: 'string' }, prevention: { type: 'string', description: 'what in PROCESS.md would have prevented the wrong decisions' } }, required: ['report'] }
const FIXED = { type: 'object', properties: {
  applied: { type: 'integer' }, not_applied: { type: 'array', items: { type: 'string' } },
  unclear_for_owner: { type: 'array', items: { type: 'string' } }, report: { type: 'string' } },
  required: ['applied', 'not_applied', 'unclear_for_owner', 'report'] }

const q = s => "'" + String(s).replace(/'/g, "'\\''") + "'"
const clerk = (dir, cmds, label) => agent(
  `Run these commands in order, exactly, each from the directory ${dir}, and stop at the first that exits non-zero:\n${cmds.map(c => '  cd ' + dir + ' && ' + c).join('\n')}\nDo nothing else: no edits, no other git commands. The shell is zsh: check each exit code with $? right after the command. Return ok=true only if every command exited 0, and output = the commands' raw stdout and stderr copied verbatim (last 80 lines), with no summary or commentary.`,
  { label, phase: 'Clerk', schema: CLERK, effort: 'low' })
const jsonLines = s => (s || '').split('\n').map(l => { try { return JSON.parse(l.trim()) } catch (e) { return null } }).filter(Boolean)
const commitOf = c => { const j = c && jsonLines(c.output).find(x => x.commit); return j && /^[0-9a-f]{6,}$/.test(j.commit) ? j.commit : null }

const extractions = new Map()
function startExtract(b) {
  if (!b || extractions.has(b.id)) return
  const chunks = []
  for (let k = 0; k < b.size; k += CHUNK) chunks.push([k + 1, Math.min(k + CHUNK, b.size)])
  extractions.set(b.id, parallel(chunks.map((c, j) => () => agent(
    `You are an extractor for batch ${b.id}. Working directory ${ROOT}. Follow ${ROOT}/EXTRACT.md exactly. Your notes: sources ${c[0]} to ${c[1]} (1-based) of the entry with id "${b.id}" in ${ROOT}/runs/plan.json (paths relative to ~/na-na-research/, except sources/repos/... paths, which are relative to ${ROOT}). Skip a note whose ${ROOT}/extract/${b.id}/<note file name>.json already exists and parses as JSON with an "items" list. Write each result to ${ROOT}/extract/${b.id}/<note file name>.json. Write nothing else anywhere; do not run git.`,
    { label: `extract ${b.id}.${j + 1}`, phase: 'Extract' }))))
}

// p: {id} for a batch, or {id, commit} for a fix or merge-repair commit
const verifier = (p, k) => agent(p.commit
  ? `You are the verifier for ${p.id}, commit ${p.commit}. Working directory ${ROOT}. Follow ${ROOT}/VERIFY.md, section "Fix and repair commits". Judge from the diff and the notes. Cite log_line as the line number in ${ROOT}/log.jsonl now. Write only ${ROOT}/review/verify-${p.id}.${k}.jsonl (JSON lines as VERIFY.md describes). Do not run git commands that change anything.`
  : `You are the verifier for batch ${p.id}. Working directory ${ROOT}. Follow ${ROOT}/VERIFY.md exactly for batch ${p.id}. Start commit: start_commit in runs/${p.id}.json. End commit: the review target, the full hash in ${ROOT}/review/targets/${p.id}.json, written by ./sb batch close and kept on main after the lane is merged (the lane branch is deleted then). Read files as of it, and put "snapshot": "<that full hash>" on every line you write. Cite log_line as the line number in ${ROOT}/log.jsonl now. Write only ${ROOT}/review/verify-${p.id}.${k}.jsonl (JSON lines as VERIFY.md describes). Do not run git commands that change anything.`,
  { label: `verify ${p.id} #${k}`, phase: 'Verify', schema: VREPORT })

const out = { rounds: [], stopReason: null }
let pending = args.pending || []
let badStreak = 0, missStreak = 0

for (let r = 0; r < rounds.length; r++) {
  if (budget.total && budget.remaining() < 1500000) { out.stopReason = `token budget nearly spent before round ${r + 1}`; break }
  const R = rounds[r]
  R.forEach(startExtract); (rounds[r + 1] || []).forEach(startExtract)
  // owner sign-offs and proposal decisions, pulled from the Atlas before any lane is cut (audit s3 gap 3)
  const PULL = `${ROOT}/../second-brain-pull/${R[0].id}`
  const pulled = await agent(
    `Read-only database export, then one command. 1) ToolSearch with query "select:ArtifactData". 2) ArtifactData action "list", url "https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX", collection "state", query {"limit": 1000}, out_dir "${PULL}". 3) The same with collection "proposals" (it may be empty). Never write to the database. 4) Run: cd ${ROOT} && ${PY} pull ${PULL} ; echo "exit=$?". Return ok=true only if both lists succeeded and the command printed exit=0; output = the command's raw output verbatim.`,
    { label: `pull sign-offs ${R[0].id}`, phase: 'Clerk', schema: CLERK, effort: 'low' })
  // guard-fails-closed (2026-11-22): a failed pull stops the run, since lanes cut on stale sign-offs can edit text the owner
  // has just signed; args.staleSignoffsOk continues on the last copy, and the round record says so
  if (!pulled || !pulled.ok) {
    const why = `sign-off pull before ${R[0].id} failed: ${pulled ? pulled.output.slice(-300) : 'agent failed'}`
    if (!args.staleSignoffsOk) { out.stopReason = why + ' (rerun with staleSignoffsOk: true to continue on the last pulled copy)'; break }
    log(why + '; continuing on the last pulled sign-offs (staleSignoffsOk)')
  }
  const fixName = pending.length ? 'fix-' + R[0].id : null
  const mk = await clerk(ROOT, [...R.map(b => `${PY} lane ${b.id} ${b.id}`), ...(fixName ? [`${PY} lane ${fixName}`] : [])], `lanes ${R[0].id}..`)
  if (!mk || !mk.ok) { out.stopReason = `could not create lanes for round ${r + 1}: ${mk ? mk.output.slice(-500) : 'clerk failed'}`; break }
  const rec = { batches: R.map(b => b.id), resolve: {}, vcount: {}, vreport: {}, fix: null, staleSignoffs: !(pulled && pulled.ok) }

  const lanes = R.map(b => (async () => {
    const wt = `${LANES_DIR}/${b.id}`
    await extractions.get(b.id)
    const res = await agent(
      `You are the resolver (ingest agent) for batch ${b.id}. Your working directory is the git worktree ${wt}: run every ./sb command there and edit only files there. Follow ${wt}/PROCESS.md exactly. The extraction files are in ${ROOT}/extract/${b.id}/ (read them there). The manifest is ${wt}/runs/${b.id}.json; process its sources in order. Every source needs at least one log line with batch "${b.id}". Run ./sb lint --agent after each source and finish with zero errors. Do not run git. Other resolvers work on other batches in parallel in their own worktrees; their items reach your store only after this round.`,
      { label: `resolve ${b.id}`, phase: 'Resolve', schema: RESOLVE })
    rec.resolve[b.id] = res ? { new_ideas: res.new_ideas, evidence_items: res.evidence_items, reworded: res.signed_off_reworded, gaps: res.store_gaps, hubs: res.hub_proposals, report: res.report.slice(0, 2000) } : null
    const closeCmd = note => `SB_ROOT=${wt} ${PY} close ${b.id} ${q(note)}`
    let cl = await clerk(wt, [closeCmd(res ? `${res.new_ideas} new ideas, ${res.evidence_items} evidence; reworded signed-off: ${res.signed_off_reworded.join(', ') || 'none'}` : 'resolver failed')], `close ${b.id}`)
    if (!cl || !cl.ok) {
      await agent(`Working directory: the git worktree ${wt}. Batch ${b.id} was closed with lint errors:\n${cl ? cl.output.slice(-2500) : ''}\nFix every error following ${wt}/PROCESS.md (a source with no log line: process it as PROCESS.md says; extractions are in ${ROOT}/extract/${b.id}/). Run ./sb lint --batch ${b.id} there until it reports 0 errors. Do not run git.`,
        { label: `repair ${b.id}`, phase: 'Resolve' })
      cl = await clerk(wt, [closeCmd('after lint repair')], `reclose ${b.id}`)
    }
    return cl && cl.ok ? b.id : null
  })())

  const fixLane = fixName ? (async () => {
    const vs = await parallel(pending.flatMap(p => [() => verifier(p, 1), () => verifier(p, 2)]))
    pending.forEach((p, k) => { rec.vreport[p.id] = [vs[2 * k], vs[2 * k + 1]] })
    const dead = pending.filter((p, k) => !vs[2 * k] || !vs[2 * k + 1]).map(p => p.id)  // a pair with either run missing is dead
    const vc = await clerk(ROOT, pending.flatMap(p => [`${PY} vmerge ${p.id}`, `${PY} vcount ${p.id}`]), `count ${pending.map(p => p.id).join(',')}`)
    const counts = jsonLines(vc && vc.output).filter(x => x.batch && (x.judged !== undefined || x.missing))
    rec.agreement = jsonLines(vc && vc.output).filter(x => x.agreement !== undefined).map(x => ({ batch: x.batch, agreement: x.agreement }))
    counts.forEach(c => { rec.vcount[c.batch] = c })
    const missing = pending.map(p => p.id).filter(id => !counts.find(c => c.batch === id && !c.missing))
    if (dead.length || missing.length) rec.verifyProblem = `verifier dead: ${dead.join(', ') || '-'}; no verify file: ${missing.join(', ') || '-'}`
    const work = counts.reduce((a, c) => a + (c.wrong || 0) + (c.missed || 0) + (c.hub_accept || 0), 0)
    if (!work) return fixName
    const wt = `${LANES_DIR}/${fixName}`
    const todo = counts.filter(c => (c.wrong || 0) + (c.missed || 0) + (c.hub_accept || 0) > 0).map(c => c.batch)
    const fx = await agent(
      `You apply verifier judgments for ${todo.join(', ')}. Your working directory is the git worktree ${wt}: run every ./sb command there and edit only files there. Follow ${wt}/FIX.md exactly, once per name, reading each verifier file from ${ROOT}/review/verify-<name>.jsonl (log lines use batch "f-<name>"). Log-line numbers in those files refer to ${ROOT}/log.jsonl, whose lines your worktree also holds at the same numbers. Use ./sb log. Do not run git.`,
      { label: `fix ${todo.join(',')}`, phase: 'Fix', schema: FIXED })
    rec.fix = fx
    // batch fix per name: fixgap completeness and the changed-since-judged check gate the commit (generic commit skipped both)
    const c = await clerk(wt, todo.map(id => `SB_ROOT=${wt} SB_VERIFY_DIR=${ROOT}/review ${PY} fix ${id} ${q('verifier fixes for ' + todo.join(', '))}`), `commit ${fixName}`)
    rec.fixCommit = commitOf(c)
    return c && c.ok ? fixName : null
  })() : null

  const done = (await Promise.all(lanes)).filter(Boolean)
  const fixDone = fixLane ? await fixLane : null
  const toMerge = [...done, ...(fixDone ? [fixDone] : [])]
  const failedLanes = R.map(b => b.id).filter(id => !done.includes(id))
  if (fixLane && !fixDone) failedLanes.push(fixName)  // a fix lane that could not commit was silently skipped in r-b139

  const mg = await clerk(ROOT, [`${PY} merge ${toMerge.join(' ')}`], `merge ${R[0].id}..`)
  const mj = jsonLines(mg && mg.output).find(x => x.merged) || null
  rec.merge = mj ? { merged: mj.merged, failed: mj.failed, overlapFiles: Object.keys(mj.overlap || {}).length, lint_ok: mj.lint_ok } : null
  let mergeOk = !!(mj && mj.lint_ok)
  let repairCommit = null
  if (mj && (!mj.lint_ok || Object.keys(mj.overlap || {}).length)) {
    await agent(
      `Working directory ${ROOT} (the main store). Parallel lanes for batches ${done.join(', ')} were just merged with a union merge. The merge report:\n${JSON.stringify(mj).slice(0, 4000)}\n0. If "promoted_while_edited" lists hub proposals, a batch lane edited a proposal the fix lane had already promoted or rejected: read the lane's version in the merged lane commit (git log --all -- <path>) and place any idea it added under the promoted hub (move its primary hub, keep the old one as also, log batch "m-<round>"), or drop it if the proposal was rejected.\n1. For each file listed under "overlap", read it and repair merge damage: a file added by two lanes (status A in both) holds two items mixed together; keep one item with both lanes' Sources and History lines, or split it into two files if they are different findings. Lines appended by both lanes to the same section are fine; never shorten or rewrite them (lines past the first 8 Implementations / 6 Sources do not count against the cap).\n2. Duplicates across lanes: list every idea and evidence file added in this round (git diff --name-status --diff-filter=A ${mj.base} HEAD -- concepts evidence). For each, run ./sb find on its statement and compare with the other files added this round. Merge true duplicates (the same claim, or the same finding from the same study even under two note paths) as PROCESS.md says for merge, logging with batch "m-${R[0].id}" via ./sb log.\n3. Run ./sb index, then ./sb lint, and fix every error.\nFollow ${ROOT}/PROCESS.md rules (append-only History and log). Do not run git.`,
      { label: `merge-repair ${R[0].id}..`, phase: 'Merge' })
    const c = await clerk(ROOT, [`${PY} commit ${q('m-' + R[0].id + ': merge repair and cross-lane dedup')}`], `commit m-${R[0].id}`)
    mergeOk = !!(c && c.ok); repairCommit = commitOf(c)
  }

  for (const id of Object.keys(rec.vcount)) {
    const v = rec.vcount[id]; if (!v || v.missing) continue
    log(`${id} verified: ${v.correct}/${v.wrong}/${v.unclear} +${v.missed} (level B ${v.rate_B}, level C ${v.rate_C}, missed ${v.missed_rate})`)
    // no-weighted-composite-score (2026-11-22): level-B errors and missed items each have their own stop rule; level-C
    // errors (retrieval, wording, extraction) are fixed by the fix lane and never stop the run
    if (/^b\d+$/.test(id)) { badStreak = v.rate_B > 0.3 ? badStreak + 1 : 0; missStreak = v.missed_rate > 0.15 ? missStreak + 1 : 0 }
  }
  rec.spent = budget.spent()
  const recJson = JSON.stringify({ ...rec, fix: rec.fix ? { applied: rec.fix.applied, not_applied: rec.fix.not_applied, unclear_for_owner: rec.fix.unclear_for_owner } : null })
  await clerk(ROOT, [`printf '%s' ${q(recJson)} | ${PY} record r-${R[0].id}`], `record ${R[0].id}`)
  out.rounds.push(rec)
  log(`round ${r + 1}/${rounds.length}: merged ${toMerge.join(', ')}${failedLanes.length ? '; FAILED ' + failedLanes.join(', ') : ''}${mergeOk ? '' : '; lint not clean after merge'}`)
  if (!mj) { out.stopReason = `merge did not run: ${mg ? mg.output.slice(-800) : 'clerk failed'}`; break }
  if (mj.failed && mj.failed.length) { out.stopReason = `merge refused lanes: ${JSON.stringify(mj.failed).slice(0, 800)}`; break }
  if (!mergeOk) { out.stopReason = `lint errors remain after merge repair in round ${r + 1}`; break }
  if (failedLanes.length) { out.stopReason = `lanes ${failedLanes.join(', ')} could not reach clean lint; not merged (worktrees kept)`; break }
  if (rec.verifyProblem) { out.stopReason = rec.verifyProblem; break }
  if (badStreak >= 2) { out.stopReason = 'level-B wrong-verdict rate above 0.3 twice running'; break }
  if (missStreak >= 2) { out.stopReason = 'missed-item rate above 0.15 twice running'; break }
  pending = [...done.map(id => ({ id })), ...(rec.fixCommit ? [{ id: fixName, commit: rec.fixCommit }] : []), ...(repairCommit ? [{ id: 'm-' + R[0].id, commit: repairCommit }] : [])]
}

// last round's verification and fixes, in the main tree
if (!out.stopReason && pending.length) {
  const vs = await parallel(pending.flatMap(p => [() => verifier(p, 1), () => verifier(p, 2)]))
  const vc = await clerk(ROOT, pending.flatMap(p => [`${PY} vmerge ${p.id}`, `${PY} vcount ${p.id}`]), 'count final')
  const fx = await agent(
    `You apply verifier judgments for ${pending.map(p => p.id).join(', ')}. Working directory ${ROOT}. Follow ${ROOT}/FIX.md exactly, once per name (log lines use batch "f-<name>"). Use ./sb log. Do not run git.`,
    { label: `fix final`, phase: 'Fix', schema: FIXED })
  const c = await clerk(ROOT, pending.map(p => `${PY} fix ${p.id} ${q('verifier fixes for ' + pending.map(p => p.id).join(', '))}`), 'commit final fixes')
  const dead = vs.filter(v => !v).length
  out.rounds.push({ final: true, vcount: jsonLines(vc && vc.output), fix: fx, commit: commitOf(c), verifiersDead: dead })
  const fails = [dead && `${dead} verifier run(s) returned nothing`, !(vc && vc.ok) && 'vmerge/vcount failed', !fx && 'fix agent returned nothing', !(c && c.ok) && 'final batch fix failed'].filter(Boolean)
  if (fails.length) out.stopReason = `final round: ${fails.join('; ')}${c ? ': ' + c.output.slice(-400) : ''}`
}

const all = out.rounds
return {
  stopReason: out.stopReason, rounds: all.length, spent: budget.spent(),
  newIdeas: all.reduce((a, r) => a + Object.values(r.resolve || {}).reduce((s, x) => s + ((x && x.new_ideas) || 0), 0), 0),
  evidence: all.reduce((a, r) => a + Object.values(r.resolve || {}).reduce((s, x) => s + ((x && x.evidence_items) || 0), 0), 0),
  reworded: all.flatMap(r => Object.values(r.resolve || {}).flatMap(x => (x && x.reworded) || [])),
  hubProposals: all.flatMap(r => Object.values(r.resolve || {}).flatMap(x => (x && x.hubs) || [])),
  verify: all.flatMap(r => Object.values(r.vcount || {}).map(v => `${v.batch} ${v.correct}/${v.wrong}/${v.unclear}+${v.missed}`)),
  unclearForOwner: all.flatMap(r => (r.fix && r.fix.unclear_for_owner) || []).slice(0, 100),
}
