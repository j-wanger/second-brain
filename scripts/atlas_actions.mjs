// atlas_actions.mjs: drives every control on the built Atlas page (site/index.html + detail.json) in headless Chromium
// and checks the visible effect of each, on a desktop and a phone viewport, for each colour mode.
//   node scripts/atlas_actions.mjs [--only phone|desktop] [--grep TEXT] [--shots DIR] [--opening-shots DIR]
// --opening-shots saves the opening view of each viewport (first colour mode) as DIR/atlas-decisions-<desktop|phone>.png.
// The page runs as in the claude.ai viewer: window.claude is replaced by an in-memory db and an owner user, seeded from
// consumption/agreed.json. d3 comes from a local copy (the sandbox has no network). Exit code 1 if any check fails.
import { chromium, devices } from 'playwright';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { execFileSync } from 'node:child_process';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = path.join(ROOT, 'site');
const D3 = process.env.D3_JS || '/Users/jwang/na-na-research/.repos/aaif-goose__goose/crates/goose-mcp/src/autovisualiser/templates/assets/d3.min.js';
const args = process.argv.slice(2); const only = args.includes('--only') ? args[args.indexOf('--only') + 1] : null;
const grep = args.includes('--grep') ? args[args.indexOf('--grep') + 1] : null;  // run only the checks whose name contains this text (focused reruns)
const shots = args.includes('--shots') ? args[args.indexOf('--shots') + 1] : null; if (shots) fs.mkdirSync(shots, { recursive: true });
const openingShots = args.includes('--opening-shots') ? args[args.indexOf('--opening-shots') + 1] : null; if (openingShots) fs.mkdirSync(openingShots, { recursive: true });
const FAILDIR = path.join(process.env.TMPDIR || '/tmp', 'atlas-fail'); fs.mkdirSync(FAILDIR, { recursive: true });
const agreed = fs.readFileSync(path.join(ROOT, 'consumption/agreed.json'), 'utf8');
// the mock database holds what the live one would: sign-offs under database ids ('/' stored as '~') and the owner's proposal decisions
const decided = fs.existsSync(path.join(ROOT, 'review/proposal-decisions.json')) ? fs.readFileSync(path.join(ROOT, 'review/proposal-decisions.json'), 'utf8') : '{}';

// the process's bundle for one decision with ideas and evidence (coverage.make_bundle), to compare with what the page records
const BUNDLE_BUILD = 'b'.repeat(40);
const PYB = JSON.parse(execFileSync('uv', ['run', '-q', '--offline', '--with', 'pyyaml', 'python', '-c',
  "import sys, json; sys.path.insert(0, 'scripts'); import coverage as c; cv = c.Coverage(ag={}, receipts=[], acceptances={}); " +
  "ag = c.agreed(); did = next(d for d in sorted(cv.decisions) if sum(1 for s in cv.decisions[d]['ideas'] if s not in ag) >= 2); " +
  "built = __import__('datetime').date.today().isoformat(); " +
  "print(json.dumps({'did': did, 'b': c.make_bundle(cv, did, '" + 'b'.repeat(40) + "', built)}))"], { cwd: ROOT, encoding: 'utf8' }).trim().split('\n').pop());
const MOCK = `(() => {
  const seed = ${agreed};
  const store = { state: Object.fromEntries(Object.entries(seed).map(([k, v]) => [k.split('/').join('~'), v])), proposals: Object.assign({}, ${decided}) }; const subs = { state: [], proposals: [] };
  window.__writes = []; window.__store = store;
  const snap = c => ({ docs: Object.entries(store[c]).map(([id, v]) => ({ id, data: () => v })) });
  const fire = c => subs[c].forEach(cb => setTimeout(() => cb(snap(c)), 0));
  const db = { collection: c => ({
    onSnapshot: (cb) => { (subs[c] = subs[c] || []).push(cb); setTimeout(() => cb(snap(c)), 0); return () => {}; },
    doc: id => { if (String(id).includes('/')) throw new Error('invalid document id (contains /): ' + id); return ({ set: async v => { window.__writes.push([c, id, v && (v.state || v.decision || v.answer)]); (store[c] = store[c] || {})[id] = v; fire(c); },
                  delete: async () => { window.__writes.push([c, id, 'deleted']); delete store[c][id]; fire(c); } }); } }) };
  window.claude = { use: async name => name === 'db' ? db : name === 'user' ? { isOwner: () => true, canEdit: () => true, id: async () => 'owner-test' } : null };
})();`;

const results = [];
async function run(label, viewport, colorMode) {
  const browser = await chromium.launch(process.env.ATLAS_MULTI ? {} : { args: ['--single-process', '--no-zygote'] });  // single-process: the macOS sandbox blocks Chromium's child-process handshake
  const ctx = await browser.newContext(viewport);
  await ctx.addInitScript(MOCK);
  // atlas.view holds a view remembered under the old key: the page must still open on Decisions
  await ctx.addInitScript(`try { localStorage.setItem('atlas.color', ${JSON.stringify(colorMode)}); localStorage.setItem('atlas.view', 'themes'); } catch (e) {}`);
  const page = await ctx.newPage();
  const errors = []; page.on('pageerror', e => errors.push(e.message)); page.on('console', m => { if (m.type() === 'error' && !/fonts|ERR_/.test(m.text())) errors.push(m.text()); });
  await page.route('**/*', r => {
    const u = r.request().url();
    if (u.includes('d3.min.js')) return r.fulfill({ path: D3, contentType: 'text/javascript' });
    if (u.startsWith('http://atlas.test/')) { const f = path.join(SITE, new URL(u).pathname.slice(1) || 'index.html'); if (!fs.existsSync(f)) return r.fulfill({ status: 404 });
      // index.html is served the way claude.ai publishes it: wrapped in a skeleton with a device-width viewport (without it a phone lays the page out at 980px)
      if (f.endsWith('index.html')) return r.fulfill({ contentType: 'text/html', body: '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>' + fs.readFileSync(f, 'utf8') + '</body></html>' });
      return r.fulfill({ path: f }); }
    return r.abort();
  });
  await page.goto('http://atlas.test/index.html');
  await page.waitForFunction(() => typeof selected !== 'undefined' && document.querySelector('#reader .drow'));
  await page.waitForTimeout(400);
  const tap = phone => async loc => { await loc.scrollIntoViewIfNeeded(); phone ? await loc.tap({ timeout: 3000 }) : await loc.click({ timeout: 3000 }); await page.waitForTimeout(450); };
  const isPhone = !!viewport.isMobile; const act = tap(isPhone);
  const g = () => page.evaluate(() => ({ selected, view, open: openTheme, colorBy, sheetH2: document.querySelector('#sheet h2')?.textContent || null,
    drawn: selected ? !!nodeSel?.filter(d => d.id === selected).size() : null, visibleNode: selected ? visible(nodeById.get(selected)) : null,
    sheetOnScreen: (() => { const r = document.getElementById('sheet').getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0 && r.height > 0 && getComputedStyle(document.getElementById('sheet')).display !== 'none'; })(),
    writes: window.__writes.length, k: d3.zoomTransform(svg.node()).k }));
  const check = async (name, fn) => {
    if (grep && !name.includes(grep)) return;
    const e0 = errors.length;
    try { const msg = await fn(); results.push({ run: label, name, ok: !msg, msg: msg || '' }); }
    catch (e) { const why = e.message.split('\n').filter(l => /intercepts|not visible|outside of the viewport|not stable|detached|waiting for/.test(l)).slice(-3).map(l => l.trim()).join(' / ');
      results.push({ run: label, name, ok: false, msg: 'threw: ' + e.message.split('\n')[0] + (why ? ' [' + why + ']' : '') });
      if (!shots) await page.screenshot({ path: path.join(FAILDIR, `${label.replace('/', '-')}-${name.replace(/\W+/g, '_')}.png`) }).catch(() => {}); }
    if (errors.length > e0) results.push({ run: label, name: name + ' (page errors)', ok: false, msg: errors.slice(e0).join(' | ') });
    if (shots) await page.screenshot({ path: path.join(shots, `${label}-${results.length}-${name.replace(/\W+/g, '_')}.png`) });
  };
  const queue = () => page.evaluate(() => queue().map(n => n.id)); const g_ = () => g();
  const cur = () => page.evaluate(() => curItem());
  // the queue item now open must be on screen: a proposal in the graph sheet, a decision in Decisions (or Themes from an essay), a question card in Questions
  const shownItem = async id => {
    if (id.startsWith('decision:')) { const s = await page.evaluate(() => ({ view, openDecision, h1: document.querySelector('#reader article h1')?.textContent })); const d = await page.evaluate(id => decById.get(id).question, id.slice(9));
      return s.view !== 'decisions' && s.view !== 'themes' ? `view is ${s.view}` : s.h1 !== d ? `reader shows "${s.h1}"` : ''; }
    if (id.startsWith('q:')) { const s = await page.evaluate(id => ({ view, card: (() => { const c = document.querySelector(`#reader .qcard[data-qid="${id}"]`); if (!c) return null; const r = c.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; })() }), id.slice(2));
      return s.view !== 'questions' ? `view is ${s.view}` : !s.card ? 'question card not on screen' : ''; }
    return needShown(await g());
  };
  const nextLoc = async () => page.locator((await page.evaluate(() => view)) === 'graph' ? '#sheet [data-next]' : '#reader [data-next]').first();
  const needShown = s => s.k != null && !(s.k > .05) ? `graph zoom is ${s.k} (graph invisible)` : !s.selected ? 'nothing selected' : s.view !== 'graph' ? `view is ${s.view}` : !s.sheetOnScreen ? 'item panel not on screen' : !s.drawn ? `node ${s.selected} not drawn in the graph (hidden in ${s.colorBy} mode)` : '';

  const noHScroll = () => page.evaluate(() => { const w = document.documentElement.scrollWidth; return w > innerWidth + 1 ? `page is ${w}px wide in a ${innerWidth}px viewport (horizontal scroll)` : ''; });
  await check('opens on Decisions (an old remembered view is ignored)', async () => {
    const r = await page.evaluate(() => ({ view, on: document.getElementById('vDecisions').classList.contains('on'), first: document.querySelector('header .seg button').id,
      tabs: [...document.querySelectorAll('header .seg')].shift().textContent, rows: document.querySelectorAll('#reader .drow').length }));
    if (r.view !== 'decisions' || !r.on) return `opening view is ${r.view}`;
    if (r.first !== 'vDecisions') return `first tab is ${r.first}`;
    if (!/Decisions.*Questions.*Theme essays.*Graph/.test(r.tabs)) return 'tabs read ' + r.tabs;
    if (openingShots && colorMode === 'cluster') await page.screenshot({ path: path.join(openingShots, `atlas-decisions-${label.split('/')[0]}.png`) });
    return !r.rows ? 'no decision rows' : noHScroll();
  });
  await check('Questions: on first entry from a fresh page, Blocking is the default filter; it shows only blocking questions, with counts on both buttons', async () => {
    await act(page.locator('#vQuestions'));
    const r = await page.evaluate(() => { const ids = [...document.querySelectorAll('#reader .qcard')].map(c => c.dataset.qid);
      const b = id => document.querySelector(`#reader [data-qfilter="${id}"]`);
      const blk = QUESTIONS.filter(isBlocking).map(q => q.id), openAll = QUESTIONS.filter(q => !answerOf(q)).length, openBlk = QUESTIONS.filter(q => isBlocking(q) && !answerOf(q)).length;
      return { ids, blk, pressed: b('blocking')?.getAttribute('aria-pressed'), tb: b('blocking')?.textContent, ta: b('all')?.textContent, openAll, openBlk,
        lede: document.querySelector('#reader .lede')?.textContent || '' }; });
    if (r.pressed !== 'true') return 'Blocking is not the pressed default';
    if (JSON.stringify(r.ids) !== JSON.stringify(r.blk)) return `shown ${r.ids.join(',')}, expected only blocking ${r.blk.join(',')}`;
    if (!r.blk.includes('theme-cite-gate') || r.blk.length !== 1) return 'blocking set is ' + r.blk.join(',');
    if (r.tb !== `Blocking (${r.openBlk} open)` || r.ta !== `All questions (${r.openAll} open)`) return `button counts read "${r.tb}" / "${r.ta}"`;
    const ledeOk = /blocking question/.test(r.lede) && /can wait/.test(r.lede);
    await act(page.locator('#vDecisions'));  // leave the page as the following checks expect it
    return ledeOk ? '' : 'lede reads ' + r.lede;
  });
  await check('Decisions list: every decision, grouped by theme in reading order', async () => {
    const r = await page.evaluate(() => {
      const want = THEMES.filter(t => (t.decisions || []).length).map(t => [t.slug, t.decisions.map(d => d.id)]);
      const got = [...document.querySelectorAll('#reader .dsec')].map(s => [s.dataset.dtheme, [...s.querySelectorAll('.drow')].map(b => b.dataset.did)]);
      const rows = [...document.querySelectorAll('#reader .drow')];
      const bad = rows.find(b => { const d = decById.get(b.dataset.did); return !d || b.querySelector('.dq')?.textContent !== d.question || b.querySelector('.dp')?.textContent !== (d.principle || d.question)
        || !/^(Agreed|Proposed|Proposed · read|Rewritten since agreed)$/.test(b.querySelector('.st')?.textContent || '') || !(b.querySelector('.dm')?.textContent || '').includes(decIdeas(d).length + ' idea')
        || !!d.openHtml !== !!b.querySelector('.st.open'); });
      const agreedN = DECISIONS.filter(d => stateOf(d).k === 'agreed').length, qOpen = QUESTIONS.filter(q => !answerOf(q)).length;
      return { want: JSON.stringify(want), got: JSON.stringify(got), n: rows.length, total: DECISIONS.length, first: want[0] && want[0][0], last: want.length && want[want.length - 1][0],
        bad: bad && bad.dataset.did, sum: document.querySelector('#reader .dsum')?.textContent.replace(/\s+/g, ' ').trim(), agreedN, qOpen,
        start: !!document.querySelector('#reader .dsum [data-start]') };
    });
    if (r.got !== r.want) return 'sections/rows differ from theme order: ' + r.got.slice(0, 160);
    if (r.n !== r.total) return `${r.n} rows for ${r.total} decisions`;
    if (r.first !== 'map' || r.last !== 'review-surface') return `order runs ${r.first} … ${r.last}`;
    if (r.bad) return `row ${r.bad} lacks its question, principle, status chip or idea count`;
    if (!r.sum.startsWith(`${r.agreedN} of ${r.total} decisions agreed · ${r.qOpen} question`) || !r.start) return 'summary line reads: ' + r.sum;
    return noHScroll();
  });
  await check('Decisions row opens its decision page; Back returns to the list', async () => {
    const row = page.locator('#reader .drow').nth(12); const id = await row.getAttribute('data-did'); await act(row);
    const s = await page.evaluate(() => ({ view, openDecision, h1: document.querySelector('#reader article h1')?.textContent, back: document.querySelector('#reader [data-dback]')?.textContent }));
    const q = await page.evaluate(id => decById.get(id).question, id);
    if (s.view !== 'decisions' || s.openDecision !== id) return `opened ${s.openDecision} in ${s.view}`;
    if (s.h1 !== q) return `page shows "${s.h1}"`;
    if (!/All decisions/.test(s.back || '')) return 'back link reads ' + s.back;
    const m = await noHScroll(); if (m) return 'decision page: ' + m;
    await act(page.locator('#reader [data-dback]'));
    const b = await page.evaluate(id => { const r = document.querySelector(`#reader .drow[data-did="${id}"]`)?.getBoundingClientRect(); return { view, openDecision, rows: document.querySelectorAll('#reader .drow').length, onScreen: !!r && r.top < innerHeight && r.bottom > 0 }; }, id);
    return b.view !== 'decisions' || b.openDecision || !b.rows ? `after Back: view ${b.view}, open ${b.openDecision}, ${b.rows} rows` : !b.onScreen ? 'the row read is not on screen after Back' : '';
  });
  await check('"Start reading" from the Decisions list', async () => {
    const q = await queue(); await act(page.locator('#reader .dsum [data-start]')); const c = await cur();
    const m = c !== q[0] ? `on ${c}, expected ${q[0]}` : await shownItem(q[0]);
    await page.evaluate(() => { openDecision = null; decView = null; openQuestion = null; selected = null; setView('decisions'); });  // the queue checks below start from the list
    await page.waitForTimeout(200); return m;
  });
  await check('decision opened from an essay: Back returns to the essay', async () => {
    await act(page.locator('#vThemes')); await page.evaluate(() => { openTheme = THEMES.find(t => !t.isMap && (t.decisions || []).length).slug; openDecision = null; renderThemes(); });
    const banner = await page.locator('#reader .ebanner').textContent().catch(() => '');
    if (!banner.includes('Written before the v2 decisions (2026-11-24); the decisions are the governing text.')) return 'essay banner reads: ' + banner;
    const l = page.locator('#reader [data-dec]').first(); const id = await l.getAttribute('data-dec'); await act(l);
    const s = await page.evaluate(() => ({ view, openDecision, openTheme })); if (s.view !== 'themes' || s.openDecision !== id) return `opened ${s.openDecision} in ${s.view}`;
    await act(page.locator('#reader [data-dback]'));
    const b = await page.evaluate(() => ({ view, openDecision, essay: !!document.querySelector('#reader [data-back]') && !!document.querySelector('#reader .ebanner') }));
    await page.evaluate(() => { openTheme = null; setView('decisions'); }); await page.waitForTimeout(200);
    return b.view !== 'themes' || b.openDecision || !b.essay ? `after Back: view ${b.view}, open ${b.openDecision}, essay shown ${b.essay}` : '';
  });
  await check('queue holds decisions, questions and proposals, no ideas or hubs', async () => {
    const r = await page.evaluate(() => { const q = queue(); const props = new Set(pendingProps().map(p => 'c:' + p.concept));
      const rank = x => ({ decision: 0, question: 1, proposal: 2 })[x.kind];
      const decOrder = DECISIONS.filter(d => stateOf(d).k !== 'agreed').map(d => 'decision:' + d.id);
      return { bad: q.filter(x => !(x.kind === 'proposal' ? props.has(x.id) : x.kind === 'decision' ? x.id.startsWith('decision:') : x.kind === 'question' && x.id.startsWith('q:'))).map(x => x.id),
        nDec: q.filter(x => x.kind === 'decision').length, nQ: q.filter(x => x.kind === 'question').length, nQs: QUESTIONS.length,
        sorted: q.every((x, i) => !i || rank(q[i - 1]) <= rank(x)), decsInOrder: JSON.stringify(q.filter(x => x.kind === 'decision').map(x => x.id)) === JSON.stringify(decOrder),
        ideas: q.filter(x => x.node && x.kind !== 'proposal').length }; });
    return r.bad.length ? 'unexpected items: ' + r.bad.slice(0, 3).join(', ') : !r.nDec ? 'no decisions in queue' : r.nQ !== r.nQs ? `${r.nQ} of ${r.nQs} questions in queue` : !r.sorted ? 'not ordered decisions, questions, proposals' : !r.decsInOrder ? 'decisions not in theme reading order' : r.ideas ? 'ideas in queue' : '';
  });
  await check('header "to read" opens first queue item', async () => {
    const q = await queue(); await act(page.locator('#nextRead'));
    const c = await cur(); return c !== q[0] ? `on ${c}, expected ${q[0]}` : shownItem(q[0]);
  });
  await check('"Next to read" advances', async () => {
    const before = await cur(); const q = await queue();
    await act(await nextLoc()); const c = await cur();
    const want = q[(q.indexOf(before) + 1) % q.length];
    return c !== want ? `on ${c}, expected ${want}` : shownItem(want);
  });
  await check('key n advances', async () => {
    if (isPhone) return '';
    const before = await cur(); await page.keyboard.press('n'); await page.waitForTimeout(400); const c = await cur();
    return c === before ? 'did not move' : shownItem(c);
  });
  await check('Next walks decisions, then questions, then proposals', async () => {
    const q = await queue(); const firstQ = q.findIndex(x => x.startsWith('q:')); if (firstQ < 1) return 'no decision before the first question';
    // the whole walk in-page (fast), then the decision -> question hand-over and the wrap-around through the buttons
    const walk = await page.evaluate(n => { const out = []; openItem(queue()[0].id); out.push(curItem()); for (let i = 1; i < n; i++) { nextToRead(); out.push(curItem()); } return out; }, q.length);
    if (JSON.stringify(walk) !== JSON.stringify(q)) return 'walk was ' + walk.slice(0, 4).join(', ') + '…';
    await page.evaluate(id => openItem(id), q[firstQ - 1]); await page.waitForTimeout(300);
    await act(await nextLoc()); let c = await cur(); if (c !== q[firstQ]) return `after the last decision Next opened ${c}, expected ${q[firstQ]}`;
    const m = await shownItem(c); if (m) return m;
    await page.evaluate(id => openItem(id), q[q.length - 1]); await page.waitForTimeout(300);
    await act(await nextLoc()); c = await cur();
    await page.evaluate(() => { openTheme = null; openDecision = null; openQuestion = null; });  // later checks expect the theme list
    return c !== q[0] ? `Next from the last item opened ${c}, expected ${q[0]}` : '';
  });
  await check('an answer saved with an older card shows that card, not today\'s wording; a legacy answer says its wording was not captured', async () => {
    const r = await page.evaluate(() => {
      const q = QUESTIONS[0], q2 = QUESTIONS[1]; const keep = [STATE['q:' + q.id], STATE['q:' + q2.id]];
      STATE['q:' + q.id] = { answer: q.options[0].key, note: '', at: '2026-11-20T00:00:00Z', by: 'owner-test',
        card: { question: 'An older question text', option: 'An older option label', options: [{ key: q.options[0].key, label: 'An older option label' }] } };
      STATE['q:' + q2.id] = { answer: q2.options[0].key, note: '', at: '2026-11-20T00:00:00Z', by: 'owner-test' };
      qFilter = 'all'; pickView('questions'); const c1 = document.querySelector(`#reader .qcard[data-qid="${q.id}"] .ans`), c2 = document.querySelector(`#reader .qcard[data-qid="${q2.id}"] .ans`);
      const out = { t1: c1 && c1.textContent, old: !!(c1 && c1.querySelector('[data-qold]')), t2: c2 && c2.textContent, legacy: !!(c2 && c2.querySelector('[data-qlegacy]')), today: q.options[0].label };
      [STATE['q:' + q.id], STATE['q:' + q2.id]] = keep; for (const k of ['q:' + q.id, 'q:' + q2.id]) if (STATE[k] === undefined) delete STATE[k]; renderAll(); return out; });
    if (!r.t1 || !r.t1.includes('An older option label') || r.t1.includes(r.today) || !r.old) return 'older card answer reads: ' + r.t1;
    if (!r.legacy || !/not captured/.test(r.t2 || '')) return 'legacy answer reads: ' + r.t2;
    return '';
  });
  await check('C1: agreeing a decision records the same bundle the process computes (items, revs, placement, fingerprint); its items read agreed via the decision', async () => {
    const r = await page.evaluate(async ({ did, build }) => {
      const d = decById.get(did); const key = skey(d), keep = STATE[key], bc = DATA.buildCommit; DATA.buildCommit = build;
      await setState(d, 'agreed'); const doc = window.__store.state[dbId(key)] || STATE[key];
      const free = d.ideas.filter(x => !STATE[x]), ideaN = byId.get('c:' + free[0]), ev = DATA.nodes.find(n => (n.type === 'evidence' || n.type === 'technique') && !STATE[n.slug] && (n.attachedTo || [])[0] && d.ideas.includes(n.attachedTo[0].to));
      const out = { bundle: doc && doc.bundle, idea: stateOf(ideaN).k, cov: !!stateOf(ideaN).covered, ev: ev ? stateOf(ev).k : 'none',
        changed: ev ? stateOf({ ...ev, rev: '0'.repeat(16) }).k : 'none',
        added: stateOf({ type: 'evidence', slug: 'zz-new-item', rev: '1'.repeat(16), attachedTo: [{ to: d.ideas[0], as: 'evidence+' }], statement: 'x' }).k };
      if (keep) await setState(d, keep.state); else await setState(d, 'proposed'); DATA.buildCommit = bc; return out; }, { did: PYB.did, build: BUNDLE_BUILD });
    if (!r.bundle) return 'no bundle recorded';
    if (JSON.stringify(r.bundle) !== JSON.stringify(PYB.b)) return `page bundle differs from coverage.make_bundle (fp ${r.bundle.fp} vs ${PYB.b.fp}; items ${r.bundle.items.length} vs ${PYB.b.items.length})`;
    if (r.idea !== 'agreed' || !r.cov || r.ev !== 'agreed') return `covered items read ${r.idea}/${r.ev}`;
    return r.changed !== 'changed_since_agreed' ? 'changed item reads ' + r.changed : r.added !== 'added_since_agreed' ? 'added item reads ' + r.added : '';
  });
  await check('C1: an agreement record without a bundle covers nothing, and a page built from uncommitted content refuses to agree a decision', async () => {
    const r = await page.evaluate(async did => {
      const d = decById.get(did), key = skey(d), keep = STATE[key];
      STATE[key] = { state: 'agreed', statement: d.statement, at: '2026-12-01T00:00:00Z' };
      const st = stateOf(byId.get('c:' + d.ideas.find(x => !STATE[x])));
      if (keep) STATE[key] = keep; else delete STATE[key];
      const bc = DATA.buildCommit; DATA.buildCommit = null; const w0 = window.__writes.length; await setState(d, 'agreed');
      const refused = window.__writes.length === w0 && !STATE[key] && /uncommitted/.test(stateNote); DATA.buildCommit = bc; stateNote = ''; renderAll();
      return { k: st.k, why: st.bundleProblem, refused }; }, PYB.did);
    if (r.k !== 'proposed' || r.why !== 'agreed without a recorded bundle') return 'bundle-less agreement reads ' + JSON.stringify(r);
    return r.refused ? '' : 'agreeing from an uncommitted build was not refused';
  });
  await check('C1: a bundle replaced in a live snapshot with the same time and fingerprint but other items is rechecked and covers nothing', async () => {
    const r = await page.evaluate(async ({ did, build }) => {
      const d = decById.get(did), key = skey(d), keep = STATE[key], bc = DATA.buildCommit; DATA.buildCommit = build;
      await setState(d, 'agreed'); const idea = byId.get('c:' + d.ideas.find(x => !STATE[x])); const before = stateOf(idea).k;
      const forged = JSON.parse(JSON.stringify(STATE[key])); forged.bundle.items.find(e => e.id === idea.slug).rev = '9'.repeat(16);
      STATE[key] = forged; const after = stateOf(idea);
      if (keep) await setState(d, keep.state); else await setState(d, 'proposed'); DATA.buildCommit = bc;
      return { before, after: after.k, why: after.bundleProblem }; }, { did: PYB.did, build: BUNDLE_BUILD });
    return r.before !== 'agreed' ? 'valid bundle reads ' + r.before : r.after !== 'proposed' || !/fingerprint/.test(r.why || '') ? 'replaced bundle reads ' + JSON.stringify(r) : '';
  });
  await check('Answer mappings embedded in the page all match their proposal exactly; a mapping whose proposal wording changed is not accepted', async () => {
    const props = fs.readFileSync(path.join(ROOT, 'review/rewording-proposals.jsonl'), 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l));
    const apps = await page.evaluate(() => DATA.answerApps || []);
    const bad = apps.filter(a => !props.some(p => p.id === a.proposal && p.concept === a.concept && p.before === a.before && p.after === a.after));
    if (!apps.length || bad.length) return `${bad.length} of ${apps.length} embedded mappings do not match a proposal exactly`;
    const r = await page.evaluate(() => { const app = DATA.answerApps[0], keep = DATA.answerApps, n = { ...byId.get('c:' + app.concept), statement: app.after + ' (edited)' };
      const qk = 'q:' + app.question, kq = STATE[qk], ks = STATE[app.concept];
      STATE[qk] = { answer: app.answer, at: app.answer_at, card: { option: app.option } }; STATE[app.concept] = { state: 'agreed', statement: app.before, at: '2026-11-20T00:00:00Z' };
      const k = stateOf(n).k; if (kq) STATE[qk] = kq; else delete STATE[qk]; if (ks) STATE[app.concept] = ks; else delete STATE[app.concept]; return k; });
    return r === 'reworded' ? '' : 'text other than the frozen after reads ' + r;
  });
  await check('Rewording accepted in an owner answer: valid only while the live answer record matches and no later sign-off exists', async () => {
    const r = await page.evaluate(() => {
      const app = (DATA.answerApps || [])[0]; if (!app) return { none: true };
      const n = { ...byId.get('c:' + app.concept), statement: app.after }, qk = 'q:' + app.question, keepQ = STATE[qk], keepS = STATE[app.concept];
      STATE[app.concept] = { state: 'agreed', statement: app.before, at: '2026-11-20T00:00:00Z' };
      STATE[qk] = { answer: app.answer, at: app.answer_at, card: { option: app.option } }; const ok = stateOf(n);
      delete STATE[qk]; const gone = stateOf(n).k;
      STATE[qk] = { answer: 'b', at: app.answer_at, card: { option: app.option } }; const other = stateOf(n).k;
      STATE[qk] = { answer: app.answer, at: app.answer_at, card: { option: app.option } }; STATE[app.concept] = { ...STATE[app.concept], at: '2026-11-26T00:00:00Z' }; const later = stateOf(n).k;
      if (keepQ) STATE[qk] = keepQ; else delete STATE[qk]; if (keepS) STATE[app.concept] = keepS; else delete STATE[app.concept];
      return { k: ok.k, acc: !!ok.acceptedInAnswer, gone, other, later }; });
    if (r.none) return 'no answer mapping embedded';
    if (r.k !== 'agreed' || !r.acc) return 'accepted rewording reads ' + r.k;
    return r.gone !== 'reworded' ? 'answer withdrawn still accepted: ' + r.gone : r.other !== 'reworded' ? 'changed answer still accepted' : r.later !== 'reworded' ? 'later sign-off did not supersede' : '';
  });
  await check('Questions: All questions shows every question, blocking first; Blocking hides the others again; a note draft survives switching', async () => {
    await act(page.locator('#vQuestions'));
    const ta = page.locator('#reader .qcard[data-qid="theme-cite-gate"] [data-qnote]'); await ta.fill('draft kept');
    await act(page.locator('#reader [data-qfilter="all"]'));
    const r = await page.evaluate(() => ({ ids: [...document.querySelectorAll('#reader .qcard')].map(c => c.dataset.qid), all: QUESTIONS.map(q => q.id),
      pressed: document.querySelector('#reader [data-qfilter="all"]').getAttribute('aria-pressed'), firstBlk: document.querySelector('#reader .qcard')?.dataset.qid,
      draft: document.querySelector('#reader .qcard[data-qid="theme-cite-gate"] [data-qnote]')?.value }));
    if (r.pressed !== 'true') return 'All not pressed after clicking it';
    if (r.ids.length !== r.all.length || r.all.some(id => !r.ids.includes(id))) return `All shows ${r.ids.length} of ${r.all.length}`;
    if (r.firstBlk !== 'theme-cite-gate') return 'first card under All is ' + r.firstBlk;
    if (r.draft !== 'draft kept') return 'note draft lost on switching to All: ' + r.draft;
    await act(page.locator('#reader [data-qfilter="blocking"]'));
    const n = await page.evaluate(() => ({ ids: [...document.querySelectorAll('#reader .qcard')].map(c => c.dataset.qid), draft: document.querySelector('#reader .qcard[data-qid="theme-cite-gate"] [data-qnote]')?.value }));
    await page.evaluate(() => { delete qDraft['theme-cite-gate']; renderQuestions(); });
    return n.ids.join(',') !== 'theme-cite-gate' ? 'Blocking after All shows ' + n.ids.join(',') : n.draft !== 'draft kept' ? 'draft lost switching back' : '';
  });
  await check('Questions: opening a can-wait question directly (queue or link) switches to All and puts its card on screen', async () => {
    await act(page.locator('#vQuestions')); await page.evaluate(() => { qFilter = 'blocking'; renderQuestions(); });
    const id = await page.evaluate(() => QUESTIONS.find(q => !isBlocking(q) && !answerOf(q))?.id); if (!id) return 'no open can-wait question';
    await page.evaluate(i => openItem('q:' + i), id); await page.waitForTimeout(300);
    const r = await page.evaluate(i => { const c = document.querySelector(`#reader .qcard[data-qid="${i}"]`); const b = c && c.getBoundingClientRect();
      return { f: qFilter, card: !!c, on: !!c?.classList.contains('on'), vis: !!b && b.top < innerHeight && b.bottom > 0 }; }, id);
    await page.evaluate(() => { qFilter = 'blocking'; renderQuestions(); });
    return r.f !== 'all' ? 'filter stayed ' + r.f : !r.card ? 'card not rendered' : !r.on ? 'card not marked open' : !r.vis ? 'card not on screen' : '';
  });
  await check('Questions: with no blocking question open, Blocking says so, keeps the answered one listed, and offers all questions', async () => {
    const r = await page.evaluate(() => { const k = 'q:theme-cite-gate', keep = STATE[k];
      STATE[k] = { answer: 'a', note: '', at: '2026-11-25T00:00:00Z', by: 'owner-test' }; qFilter = 'blocking'; pickView('questions');
      const out = { empty: !!document.querySelector('#reader [data-qempty]'), text: document.querySelector('#reader [data-qempty]')?.textContent || '',
        answered: !!document.querySelector('#reader .qcard.done[data-qid="theme-cite-gate"]'), tb: document.querySelector('#reader [data-qfilter="blocking"]')?.textContent };
      document.querySelector('#reader [data-qshowall]')?.click();
      out.after = { f: qFilter, n: document.querySelectorAll('#reader .qcard').length, all: QUESTIONS.length };
      if (keep === undefined) delete STATE[k]; else STATE[k] = keep; qFilter = 'blocking'; renderAll(); return out; });
    if (!r.empty || !/No blocking questions are open/.test(r.text)) return 'no empty-state message: ' + r.text;
    if (!r.answered) return 'answered blocking card not listed under Blocking';
    if (r.tb !== 'Blocking (0 open)') return 'Blocking button reads ' + r.tb;
    return r.after.f !== 'all' || r.after.n !== r.after.all ? 'show-all link gave ' + JSON.stringify(r.after) : '';
  });
  await check('answering a question stores q:<id> and leaves the queue', async () => {
    const qid = await page.evaluate(() => (queue().find(x => x.kind === 'question') || {}).id); if (!qid) return 'no open question';
    await page.evaluate(id => openItem(id), qid); await page.waitForTimeout(300);
    const card = page.locator(`#reader .qcard[data-qid="${qid.slice(2)}"]`);
    if (!(await card.locator('.rec').count())) return 'no option marked recommended';
    await card.locator('[data-qnote]').fill('test note');
    const opt = card.locator('[data-qans]').first(); const key = await opt.getAttribute('data-qans'); await act(opt);
    const r = await page.evaluate(id => ({ doc: window.__store.state[id], w: window.__writes.slice(-1)[0], inQ: queue().some(x => x.id === id),
      shown: !!document.querySelector(`#reader .qcard.done[data-qid="${id.slice(2)}"] .ans`) }), qid);
    if (!r.doc || r.doc.answer !== key || r.doc.note !== 'test note' || r.doc.by !== 'owner-test' || !/^\d{4}-\d\d-\d\dT/.test(r.doc.at || '')) return 'db doc ' + JSON.stringify(r.doc);
    if (!r.w || r.w[0] !== 'state' || r.w[1] !== qid) return 'last write ' + JSON.stringify(r.w);
    if (r.inQ) return 'answered question still in queue';
    if (!r.shown) return 'answered card does not show the answer';
    const closed = await page.evaluate(() => ({ want: (DATA.questionsClosed || []).length, el: !!document.querySelector('#reader details.qclosed'), open: !!document.querySelector('#reader details.qclosed[open]') }));
    return closed.want && !closed.el ? 'closed-or-moot list missing' : closed.open ? 'closed-or-moot list not collapsed' : '';
  });
  await check('idea under an agreed decision shows "Covered by decision"', async () => {
    const r = await page.evaluate(() => { const d = DECISIONS.find(d => (d.ideas || []).some(s => nodeById.get('c:' + s) && !STATE[s]));
      return d && { dec: d.id, idea: 'c:' + d.ideas.find(s => nodeById.get('c:' + s) && !STATE[s]), q: d.question }; });
    if (!r) return 'no decision with an unsigned idea';
    const n0 = await page.evaluate(() => nodes.filter(n => n.type === 'idea' && stateOf(n).k === 'agreed').length);
    await page.evaluate(id => openItem('decision:' + id), r.dec); await page.waitForTimeout(300);
    const b = page.locator('#reader [data-tst="agreed"]'); if (!(await b.count())) { await page.evaluate(id => setState(decById.get(id), 'proposed'), r.dec); await page.waitForTimeout(200); }
    await act(page.locator('#reader [data-tst="agreed"]'));
    await page.evaluate(id => goNode(id), r.idea); await page.waitForTimeout(400);
    const txt = await page.locator('#sheet .state').first().textContent();
    const n1 = await page.evaluate(() => nodes.filter(n => n.type === 'idea' && stateOf(n).k === 'agreed').length);
    const hdr = await page.locator('#progress').textContent();
    const own = await page.evaluate(id => { setState(nodeById.get(id), 'read'); return stateOf(nodeById.get(id)).k; }, r.idea);  // own state wins
    await page.evaluate(([id, dec]) => { setState(nodeById.get(id), 'proposed'); setState(decById.get(dec), 'proposed'); }, [r.idea, r.dec]); await page.waitForTimeout(200);
    if (!txt.includes('Covered by decision') || !txt.includes(r.q)) return 'sheet says: ' + txt.slice(0, 120);
    if (n1 <= n0) return `agreed idea count ${n0} -> ${n1}`;
    if (!hdr.includes(`${n1} ideas agreed`)) return 'header: ' + hdr;
    await page.evaluate(() => { openTheme = null; openDecision = null; });
    return own !== 'read' ? `own state did not win (${own})` : '';
  });
  // find a proposed (unread) idea and walk Mark read -> Agree -> Reset
  await check('Mark read / Agree / Reset on an idea', async () => {
    const id = await page.evaluate(() => (nodes.find(n => n.type === 'idea' && stateOf(n).k === 'proposed' && !pendingProps(n.slug).length) || {}).id);
    if (!id) return 'no unread idea';
    await page.evaluate(id => goNode(id), id); await page.waitForTimeout(400);
    const key = await page.evaluate(id => skey(nodeById.get(id)), id);
    const st = () => page.evaluate(k => STATE[k]?.state || 'none', key);
    await act(page.locator('#sheet [data-st="read"]')); if (await st() !== 'read') return 'Mark read did not set read';
    await act(page.locator('#sheet [data-st="agreed"]')); if (await st() !== 'agreed') return 'Agree did not set agreed';
    await act(page.locator('#sheet [data-st="proposed"]')); if (await st() !== 'none') return 'Reset did not clear';
    const w = await page.evaluate(() => window.__writes.slice(-3).map(x => x[2]).join(','));
    return w !== 'read,agreed,deleted' ? 'db writes were ' + w : '';
  });
  await check('Keep signed wording on a proposal', async () => {
    const pid = await page.evaluate(() => { const p = pendingProps()[0]; if (!p) return null; goNode('c:' + p.concept); return p.id; });
    if (!pid) return 'no pending proposal'; await page.waitForTimeout(400);
    await act(page.locator(`#sheet [data-rej="${pid}"]`));
    const d = await page.evaluate(pid => DEC[pid]?.decision, pid);
    // undo so the next run starts clean
    return d !== 'rejected' ? `decision ${d}` : '';
  });
  await check('sheet link (hub) opens the hub', async () => {
    const id = await page.evaluate(() => nodes.filter(n => n.type === 'idea').sort((a, b) => b.pr - a.pr)[0].id); await page.evaluate(id => goNode(id), id); await page.waitForTimeout(300);
    const l = page.locator('#sheet [data-go^="hub:"]').first(); const want = await l.getAttribute('data-go');
    await act(l); const s = await g(); return s.selected !== want ? `selected ${s.selected}, expected ${want}` : needShown(s);
  });
  await check('sheet link (idea in hub list) opens the idea', async () => {
    const l = page.locator('#sheet [data-go^="c:"]').first(); const want = await l.getAttribute('data-go');
    await act(l); const s = await g(); return s.selected !== want ? `selected ${s.selected}, expected ${want}` : needShown(s);
  });
  await check('graph node click opens it', async () => {
    if (isPhone) await page.locator('#graph').scrollIntoViewIfNeeded();
    const id = await page.evaluate(() => { const vn = nodes.filter(n => visible(n) && n.type === 'idea'); const t = d3.zoomTransform(svg.node()); const r = svg.node().getBoundingClientRect();
      const on = vn.filter(n => { const [x, y] = t.apply([n.x, n.y]); return x > 40 && y > 40 && x < r.width - 60 && y < r.height - 60; }); return on.sort((a, b) => b.pr - a.pr)[0]?.id; });
    if (!id) return 'no idea node on screen';
    const [x, y] = await page.evaluate(id => { const n = nodeById.get(id); const [x, y] = d3.zoomTransform(svg.node()).apply([n.x, n.y]); const r = svg.node().getBoundingClientRect(); return [r.left + x, r.top + y]; }, id);
    isPhone ? await page.touchscreen.tap(x, y) : await page.mouse.click(x, y); await page.waitForTimeout(450);
    const s = await g(); return s.selected !== id ? `selected ${s.selected}, expected ${id}` : '';
  });
  await check('"Start reading" from the Graph overview opens the first decision', async () => {
    await page.evaluate(() => { setView('graph'); selected = null; renderAll(); }); await page.waitForTimeout(300);
    const q = await queue(); if (!q[0].startsWith('decision:')) return `queue starts with ${q[0]}, not a decision`;
    await act(page.locator('#sheet [data-next]').first()); const c = await cur();
    const v = await page.evaluate(() => view);
    const m = c !== q[0] ? `on ${c}, expected ${q[0]}` : v !== 'decisions' ? `view is ${v}, expected decisions` : await shownItem(q[0]);
    const id = await page.evaluate(() => nodes.filter(n => n.type === 'idea').sort((a, b) => b.pr - a.pr)[0].id);  // back to an idea in the graph for the checks below
    await page.evaluate(id => goNode(id), id); await page.waitForTimeout(400); return m;
  });
  if (isPhone) await check('"Back to map" button', async () => {
    await act(page.locator('#sheet .tomap')); const top = await page.evaluate(() => document.getElementById('graph').getBoundingClientRect().top);
    return Math.abs(top) > 80 ? `graph top at ${Math.round(top)}px after scroll` : '';
  });
  await check('rail cluster opens its focus', async () => {
    const l = page.locator('#rail .cl').nth(1); await act(l); const s = await g(); return !s.selected ? 'nothing selected' : needShown(s);
  });
  await check('search picks a result', async () => {
    await page.locator('#q').scrollIntoViewIfNeeded(); await page.locator('#q').fill('verifier'); await page.waitForTimeout(200);
    const b = page.locator('#results button').first(); const txt = await page.evaluate(() => hits[0].label);
    await act(b); const s = await g(); return s.sheetH2 !== txt ? `sheet shows "${s.sheetH2}", expected "${txt}"` : needShown(s);
  });
  await check('zoom buttons', async () => {
    const k0 = await page.evaluate(() => d3.zoomTransform(svg.node()).k); await act(page.locator('#zin')); await page.waitForTimeout(400);
    const k1 = await page.evaluate(() => d3.zoomTransform(svg.node()).k); await act(page.locator('#zfit')); await page.waitForTimeout(800);
    return k1 <= k0 ? 'zoom in did not zoom' : '';
  });
  await check('agreeing a decision stores it under a db id with ~ for / and reads it back under decision:<theme>/<n>', async () => {
    const r = await page.evaluate(async () => {
      const d = DECISIONS.find(x => x.id.includes('/')); const key = skey(d); const prev = STATE[key];
      await setState(d, 'agreed'); const raw = Object.keys(window.__store.state).filter(k => k.startsWith('decision:'));
      const out = { key, stored: raw.includes(key.split('/').join('~')), slashStored: raw.includes(key), st: STATE[key] && STATE[key].state, text: STATE[key] && STATE[key].statement === d.statement };
      await setState(d, prev ? prev.state : 'proposed'); return out; });
    if (!r.stored || r.slashStored) return 'db ids: ' + JSON.stringify(r);
    return r.st !== 'agreed' || !r.text ? 'read back ' + JSON.stringify(r) : '';
  });
  await check('the page\'s sign-off state equals the process\'s effective coverage (scripts/coverage.py) for every idea, evidence and technique', async () => {
    const r = await page.evaluate(() => { const bad = []; let n = 0;
      for (const x of nodes) { if (!x.cov) continue; n++; const k = stateOf(x).k; if (k !== x.cov) bad.push(`${x.slug}: page ${k}, process ${x.cov}`); }
      return { n, bad: bad.slice(0, 5), nb: bad.length }; });
    return !r.n ? 'no coverage values in the build' : r.nb ? `${r.nb} of ${r.n} differ: ${r.bad.join('; ')}` : '';
  });
  await check('Themes view: open a theme, sign it, back', async () => {
    await act(page.locator('#vThemes')); if ((await g()).view !== 'themes') return 'Themes button did not switch';
    await act(page.locator('#reader .card').nth(1)); if (!(await page.evaluate(() => openTheme))) return 'card did not open';
    const slug = await page.evaluate(() => openTheme); const tk = await page.evaluate(s => skey(THEMES.find(t => t.slug === s)), slug);
    const b = page.locator('#reader [data-tst]').first(); const want = await b.getAttribute('data-tst'); await act(b);
    const st = await page.evaluate(k => STATE[k]?.state || 'proposed', tk); if (st !== want) return `theme state ${st}, expected ${want}`;
    await act(page.locator('#reader [data-back]')); return (await page.evaluate(() => openTheme)) ? 'back did not close' : '';
  });
  await check('decision: open from a theme, sign it, back', async () => {
    await act(page.locator('#vThemes')); await page.evaluate(() => { openTheme = THEMES.find(t => (t.decisions || []).length).slug; openDecision = null; renderThemes(); });
    const l = page.locator('#reader [data-dec]').first(); const id = await l.getAttribute('data-dec'); await act(l);
    if ((await page.evaluate(() => openDecision)) !== id) return 'decision did not open';
    const b = page.locator('#reader [data-tst]').first(); const want = await b.getAttribute('data-tst'); await act(b);
    const st = await page.evaluate(k => STATE[k]?.state || 'proposed', 'decision:' + id); if (st !== want) return `decision state ${st}, expected ${want}`;
    const il = page.locator('#reader article [data-go^="c:"]').first();
    if (await il.count()) { const g = await il.getAttribute('data-go'); await act(il); const s2 = await g_(); if (s2.selected !== g) return `idea link opened ${s2.selected}`; await act(page.locator('#vThemes')); }
    await act(page.locator('#reader [data-dback]')); const still = await page.evaluate(() => openDecision);
    await act(page.locator('#reader [data-back]'));  // leave the theme list showing, as the next check expects
    return still ? 'back did not close the decision' : '';
  });
  await check('theme idea link opens the idea in the graph', async () => {
    await act(page.locator('#reader .card').nth(1));
    const l = page.locator('#reader article [data-go^="c:"]').first(); if (!(await l.count())) return 'theme cites no idea links';
    const want = await l.getAttribute('data-go'); await act(l); const s = await g(); return s.selected !== want ? `selected ${s.selected}, expected ${want}` : needShown(s);
  });
  await check('theme hub chip opens the hub in the graph', async () => {
    await act(page.locator('#vThemes')); await page.evaluate(() => { openTheme = THEMES.find(t => !t.isMap).slug; renderThemes(); });
    const l = page.locator('#reader article .chips [data-go^="hub:"]').first(); const want = await l.getAttribute('data-go');
    await act(l); const s = await g(); return s.selected !== want ? `selected ${s.selected}, expected ${want}` : needShown(s);
  });
  await check('Graph button', async () => { await act(page.locator('#vThemes')); await act(page.locator('#vGraph')); return (await g()).view !== 'graph' ? 'did not switch' : ''; });
  await check('colour buttons', async () => {
    for (const [id, m] of [['#byHub', 'hub'], ['#byProject', 'project'], ['#byCluster', 'cluster']]) { await act(page.locator(id)); const c = (await g()).colorBy; if (c !== m) return `${id} left colorBy ${c}`; }
    await page.waitForTimeout(1800); const m = colorMode; await act(page.locator({ hub: '#byHub', cluster: '#byCluster', project: '#byProject' }[m])); return '';
  });
  await check('toggles: Shape, Evidence, Sources', async () => {
    await act(page.locator('#showShape')); if (await page.locator('#shape').isHidden()) return 'Shape did not show';
    await act(page.locator('#showShape'));
    await page.evaluate(() => { for (const id of ['showAtt', 'showSrc']) { const c = document.getElementById(id); if (c.checked) { c.checked = false; c.onchange({ target: c }); } } });
    const n0 = await page.evaluate(() => nodeSel.size()); await act(page.locator('#showAtt')); const n1 = await page.evaluate(() => nodeSel.size());
    await act(page.locator('#showAtt')); if (colorMode !== 'project' && n1 <= n0) return 'Evidence toggle drew nothing';  // project colouring shows only projects, features and governed ideas
    await act(page.locator('#showSrc')); const n2 = await page.evaluate(() => nodeSel.size()); await act(page.locator('#showSrc'));
    return colorMode !== 'project' && n2 <= n0 ? 'Sources toggle drew nothing' : '';
  });
  await browser.close();
}

const VIEWS = { desktop: { viewport: { width: 1440, height: 900 } }, phone: { ...devices['iPhone 13'] } };
for (const [vn, vp] of Object.entries(VIEWS)) {
  if (only && only !== vn) continue;
  for (const mode of ['cluster', 'hub', 'project']) await run(`${vn}/${mode}`, vp, mode);
}
const bad = results.filter(r => !r.ok);
for (const r of results) console.log(`${r.ok ? 'ok  ' : 'FAIL'} ${r.run.padEnd(16)} ${r.name}${r.msg ? ' — ' + r.msg : ''}`);
console.log(`\n${results.length - bad.length}/${results.length} passed` + (bad.length ? `; failure screenshots in ${FAILDIR}` : ''));
process.exit(bad.length ? 1 : 0);
