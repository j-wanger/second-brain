// Failure injection for review/workflows/ingest-one.js (Codex handoff 2026-11-24, gap A): the workflow must never
// report success when a required agent returns nothing or reports failure, and success always defers to batch audit.
//   node scripts/tests/test_ingest_one.mjs
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'
const src = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), '../../review/workflows/ingest-one.js'), 'utf8').replace('export const meta', 'const meta')
const run = (agentImpl) => new Function('args', 'agent', 'parallel', 'phase', `return (async () => {${src}})()`)(
  { batch: 'bT', sources: '' }, agentImpl, fs => Promise.all(fs.map(f => f())), () => {})
const ok = { report: 'r', new_ideas: [], commit: 'abc', snapshot: 'a'.repeat(40), lint_ok: true }, v = { counts: '1/0/0', report: 'r' }
const by = m => async (p, o) => { const l = o.label; for (const [k, val] of Object.entries(m)) if (l.startsWith(k)) return typeof val === 'function' ? val(l) : val; return null }
const cases = [
  ['all agents return nothing', async () => null, r => r.ok === false && /resolver/.test(r.stopReason)],
  ['resolver returns no full snapshot hash', by({ resolve: { ...ok, snapshot: 'abc' } }), r => r.ok === false && /snapshot/.test(r.stopReason)],
  ['resolver reports lint failure', by({ resolve: { ...ok, lint_ok: false } }), r => r.ok === false && /lint/.test(r.stopReason)],
  ['one verifier missing', by({ resolve: ok, 'verify bT #1': v, 'verify bT #2': null, fix: ok }), r => r.ok === false && /verifier run\(s\) returned nothing: 2/.test(r.stopReason)],
  ['both verifiers missing', by({ resolve: ok, fix: ok }), r => r.ok === false && /1, 2/.test(r.stopReason)],
  ['fixer returns nothing', by({ resolve: ok, verify: v }), r => r.ok === false && /fix agent returned nothing/.test(r.stopReason)],
  ['fixer reports no commit', by({ resolve: ok, verify: v, fix: { ...ok, commit: '' } }), r => r.ok === false && /fix agent/.test(r.stopReason)],
  ['all succeed: ok stays false (status pending-audit) until the orchestrator audit passes', by({ resolve: ok, verify: v, fix: ok }), r => r.ok === false && r.status === 'pending-audit' && r.next === './sb batch audit bT'],
]
let pass = 0
for (const [name, impl, want] of cases) { const r = await run(impl); const good = want(r); pass += good; console.log((good ? 'ok   ' : 'FAIL ') + name + (good ? '' : ' -> ' + JSON.stringify(r).slice(0, 200))) }
console.log(`${pass}/${cases.length} cases pass`); process.exit(pass === cases.length ? 0 : 1)
