// atlas_actions.mjs: drives every control on the built Atlas page (site/index.html + detail.json) in headless Chromium
// and checks the visible effect of each, on a desktop and a phone viewport, for each colour mode.
//   node scripts/atlas_actions.mjs [--only phone|desktop] [--shots DIR]
// The page runs as in the claude.ai viewer: window.claude is replaced by an in-memory db and an owner user, seeded from
// consumption/agreed.json. d3 comes from a local copy (the sandbox has no network). Exit code 1 if any check fails.
import { chromium, devices } from 'playwright';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = path.join(ROOT, 'site');
const D3 = process.env.D3_JS || '/Users/jwang/na-na-research/.repos/aaif-goose__goose/crates/goose-mcp/src/autovisualiser/templates/assets/d3.min.js';
const args = process.argv.slice(2); const only = args.includes('--only') ? args[args.indexOf('--only') + 1] : null;
const shots = args.includes('--shots') ? args[args.indexOf('--shots') + 1] : null; if (shots) fs.mkdirSync(shots, { recursive: true });
const FAILDIR = path.join(process.env.TMPDIR || '/tmp', 'atlas-fail'); fs.mkdirSync(FAILDIR, { recursive: true });
const agreed = fs.readFileSync(path.join(ROOT, 'consumption/agreed.json'), 'utf8');

const MOCK = `(() => {
  const seed = ${agreed};
  const store = { state: Object.assign({}, seed), proposals: {} }; const subs = { state: [], proposals: [] };
  window.__writes = [];
  const snap = c => ({ docs: Object.entries(store[c]).map(([id, v]) => ({ id, data: () => v })) });
  const fire = c => subs[c].forEach(cb => setTimeout(() => cb(snap(c)), 0));
  const db = { collection: c => ({
    onSnapshot: (cb) => { (subs[c] = subs[c] || []).push(cb); setTimeout(() => cb(snap(c)), 0); return () => {}; },
    doc: id => ({ set: async v => { window.__writes.push([c, id, v && v.state || v && v.decision]); (store[c] = store[c] || {})[id] = v; fire(c); },
                  delete: async () => { window.__writes.push([c, id, 'deleted']); delete store[c][id]; fire(c); } }) }) };
  window.claude = { use: async name => name === 'db' ? db : name === 'user' ? { isOwner: () => true, canEdit: () => true } : null };
})();`;

const results = [];
async function run(label, viewport, colorMode) {
  const browser = await chromium.launch(process.env.ATLAS_MULTI ? {} : { args: ['--single-process', '--no-zygote'] });  // single-process: the macOS sandbox blocks Chromium's child-process handshake
  const ctx = await browser.newContext(viewport);
  await ctx.addInitScript(MOCK);
  await ctx.addInitScript(`try { localStorage.setItem('atlas.color', ${JSON.stringify(colorMode)}); } catch (e) {}`);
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
  await page.waitForFunction(() => typeof selected !== 'undefined' && document.querySelector('#reader .card'));
  await page.waitForTimeout(400);
  const tap = phone => async loc => { await loc.scrollIntoViewIfNeeded(); phone ? await loc.tap({ timeout: 3000 }) : await loc.click({ timeout: 3000 }); await page.waitForTimeout(450); };
  const isPhone = !!viewport.isMobile; const act = tap(isPhone);
  const g = () => page.evaluate(() => ({ selected, view, open: openTheme, colorBy, sheetH2: document.querySelector('#sheet h2')?.textContent || null,
    drawn: selected ? !!nodeSel?.filter(d => d.id === selected).size() : null, visibleNode: selected ? visible(nodeById.get(selected)) : null,
    sheetOnScreen: (() => { const r = document.getElementById('sheet').getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0 && r.height > 0 && getComputedStyle(document.getElementById('sheet')).display !== 'none'; })(),
    writes: window.__writes.length, k: d3.zoomTransform(svg.node()).k }));
  const check = async (name, fn) => {
    const e0 = errors.length;
    try { const msg = await fn(); results.push({ run: label, name, ok: !msg, msg: msg || '' }); }
    catch (e) { const why = e.message.split('\n').filter(l => /intercepts|not visible|outside of the viewport|not stable|detached|waiting for/.test(l)).slice(-3).map(l => l.trim()).join(' / ');
      results.push({ run: label, name, ok: false, msg: 'threw: ' + e.message.split('\n')[0] + (why ? ' [' + why + ']' : '') });
      if (!shots) await page.screenshot({ path: path.join(FAILDIR, `${label.replace('/', '-')}-${name.replace(/\W+/g, '_')}.png`) }).catch(() => {}); }
    if (errors.length > e0) results.push({ run: label, name: name + ' (page errors)', ok: false, msg: errors.slice(e0).join(' | ') });
    if (shots) await page.screenshot({ path: path.join(shots, `${label}-${results.length}-${name.replace(/\W+/g, '_')}.png`) });
  };
  const queue = () => page.evaluate(() => queue().map(n => n.id)); const g_ = () => g();
  const needShown = s => s.k != null && !(s.k > .05) ? `graph zoom is ${s.k} (graph invisible)` : !s.selected ? 'nothing selected' : s.view !== 'graph' ? `view is ${s.view}` : !s.sheetOnScreen ? 'item panel not on screen' : !s.drawn ? `node ${s.selected} not drawn in the graph (hidden in ${s.colorBy} mode)` : '';

  await check('header "to read" opens first queue item', async () => {
    const q = await queue(); await act(page.locator('#nextRead'));
    const s = await g(); return s.selected !== q[0] ? `selected ${s.selected}, expected ${q[0]}` : needShown(s);
  });
  await check('"Next to read" advances', async () => {
    const before = (await g()).selected; const q = await queue();
    await act(page.locator('#sheet [data-next]').first()); const s = await g();
    const want = q[(q.indexOf(before) + 1) % q.length];
    return s.selected !== want ? `selected ${s.selected}, expected ${want}` : needShown(s);
  });
  await check('key n advances', async () => {
    if (isPhone) return '';
    const before = (await g()).selected; await page.keyboard.press('n'); await page.waitForTimeout(400); const s = await g();
    return s.selected === before ? 'did not move' : needShown(s);
  });
  // find a proposed (unread) idea and walk Mark read -> Agree -> Reset
  await check('Mark read / Agree / Reset on an idea', async () => {
    const id = await page.evaluate(() => (queue().find(n => n.type === 'idea' && stateOf(n).k === 'proposed' && !pendingProps(n.slug).length) || {}).id);
    if (!id) return 'no unread idea in queue';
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
    const id = await page.evaluate(() => (queue().find(n => n.type === 'idea') || {}).id); await page.evaluate(id => goNode(id), id); await page.waitForTimeout(300);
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
  await check('"Start reading" from overview', async () => {
    await page.evaluate(() => { selected = null; renderAll(); }); await page.waitForTimeout(200);
    const q = await queue(); await act(page.locator('#sheet [data-next]').first()); const s = await g();
    return s.selected !== q[0] ? `selected ${s.selected}, expected ${q[0]}` : needShown(s);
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
