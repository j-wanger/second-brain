// Failure injection for review/workflows/ingest-one.js (Codex handoff 2026-11-24, gap A): the workflow must never
// report success when a required agent returns nothing or reports failure, and success always defers to batch audit.
//   node scripts/tests/test_ingest_one.mjs
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'
const src = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), '../../review/workflows/ingest-one.js'), 'utf8').replace('export const meta', 'const meta')
const run = (agentImpl, extra = {}) => new Function('args', 'agent', 'parallel', 'phase', `return (async () => {${src}})()`)(
  { batch: 'bT', sources: '', ...extra }, agentImpl, fs => Promise.all(fs.map(f => f())), () => {})
const ok = { report: 'r', new_ideas: [], commit: 'abc', snapshot: 'a'.repeat(40), lint_ok: true }, v = { counts: '1/0/0', report: 'r' }
const by = m => async (p, o) => { const l = o.label; for (const [k, val] of Object.entries(m)) if (l.startsWith(k)) return typeof val === 'function' ? val(l) : val; return null }
const cases = [
  ['all agents return nothing', async () => null, r => r.ok === false && /resolver/.test(r.stopReason)],
  ['resolver returns no full snapshot hash', by({ resolve: { ...ok, snapshot: 'abc' } }), r => r.ok === false && /snapshot/.test(r.stopReason)],
  ['resolver reports new ideas: stop before verification (placement is by hand, not automated)', async (p, o) => o.label.startsWith('resolve') ? { ...ok, new_ideas: ['a-new-idea'] } : o.label.startsWith('verify') ? (() => { throw new Error('verifier ran') })() : null,
    r => r.ok === false && r.status === 'needs-placement' && r.new_ideas[0] === 'a-new-idea' && /retarget/.test(r.next)],
  ['verifier prompts point at the retrieval packets as supplied material', async (p, o) => { if (o.label.startsWith('verify')) globalThis.__vp = p; return o.label.startsWith('resolve') ? ok : null },
    r => /review\/retrieval\/bT\//.test(globalThis.__vp || '')],
  ['verifier prompts ask for the decision-fit judgment on every material line', async (p, o) => { if (o.label.startsWith('verify')) globalThis.__vp2 = p; return o.label.startsWith('resolve') ? ok : null },
    r => /decision-fit lens/.test(globalThis.__vp2 || '') && /scope_unchanged/.test(globalThis.__vp2 || '')],
  ['resolver reports lint failure', by({ resolve: { ...ok, lint_ok: false } }), r => r.ok === false && /lint/.test(r.stopReason)],
  ['one verifier missing', by({ resolve: ok, 'verify bT #1': v, 'verify bT #2': null, fix: ok }), r => r.ok === false && /verifier run\(s\) returned nothing: 2/.test(r.stopReason)],
  ['both verifiers missing', by({ resolve: ok, fix: ok }), r => r.ok === false && /1, 2/.test(r.stopReason)],
  ['fixer returns nothing', by({ resolve: ok, verify: v }), r => r.ok === false && /fix agent returned nothing/.test(r.stopReason)],
  ['fixer reports no commit', by({ resolve: ok, verify: v, fix: { ...ok, commit: '' } }), r => r.ok === false && /fix agent/.test(r.stopReason)],
  ['fixer returns no full final snapshot', by({ resolve: ok, verify: v, fix: { ...ok, final_snapshot: 'abc', obligations: 1 } }), r => r.ok === false && /final_snapshot/.test(r.stopReason)],
  ['final-state verifier returns nothing when there are obligations', by({ resolve: ok, verify: v, fix: { ...ok, final_snapshot: 'b'.repeat(40), obligations: 2 } }), r => r.ok === false && /final-state verifier returned nothing/.test(r.stopReason)],
  ['no obligations: no final verifier is run, and the result still waits for the audit', by({ resolve: ok, verify: v, fix: { ...ok, final_snapshot: 'b'.repeat(40), obligations: 0 } }), r => r.ok === false && r.status === 'pending-audit' && r.final === null],
  ['all succeed: ok stays false (status pending-audit) until the orchestrator audit passes', by({ resolve: ok, verify: v, fix: { ...ok, final_snapshot: 'b'.repeat(40), obligations: 1 }, final: v }), r => r.ok === false && r.status === 'pending-audit' && r.next === './sb batch audit bT' && !!r.final],
]
// resume (args.resume_snapshot): the resolver is skipped and the verifiers judge exactly the resumed pinned hash
const RS = 'c'.repeat(40), seen = []
const rec = m => async (p, o) => { seen.push([o.label, p]); return by(m)(p, o) }
cases.push(
  ['resume: no resolver runs, both verifier prompts pin the resumed hash, fix and final still end pending-audit',
   rec({ verify: v, fix: { ...ok, final_snapshot: 'b'.repeat(40), obligations: 1 }, final: v }),
   r => r.ok === false && r.status === 'pending-audit' && !seen.some(([l]) => l.startsWith('resolve'))
        && seen.filter(([l]) => l.startsWith('verify')).length === 2 && seen.filter(([l]) => l.startsWith('verify')).every(([, p]) => p.includes(`Judge commit ${RS}`)), { resume_snapshot: RS }],
  ['resume: a malformed hash starts no agent', async (p, o) => { throw new Error('agent started: ' + o.label) },
   r => r.ok === false && /snapshot/.test(r.stopReason), { resume_snapshot: 'abc' }],
  ['resume: a missing resumed verifier run prevents the fixer', async (p, o) => o.label === 'verify bT #1' ? v : o.label.startsWith('fix') ? (() => { throw new Error('fixer ran') })() : null,
   r => r.ok === false && /verifier run\(s\) returned nothing: 2/.test(r.stopReason), { resume_snapshot: RS }])
let pass = 0
for (const [name, impl, want, extra] of cases) { const r = await run(impl, extra); const good = want(r); pass += good; console.log((good ? 'ok   ' : 'FAIL ') + name + (good ? '' : ' -> ' + JSON.stringify(r).slice(0, 200))) }
console.log(`${pass}/${cases.length} cases pass`); process.exit(pass === cases.length ? 0 : 1)
