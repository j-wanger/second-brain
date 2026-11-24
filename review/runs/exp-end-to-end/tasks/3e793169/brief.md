`pi-review` launches a `pi` reviewer child in an immutable checkout of the reviewed tree, under a liveness watchdog, after reserving a review round. Before the launch it builds a one-line context-load log (what prompts and context files the child will receive) that later feeds an outcome meter; the log is informational and is appended when the child spawns. `piContextLoad` measures the context files by locating the installed pi package, importing its public entry and calling its `loadProjectContextFiles` export; the same helper is used by the builder launcher `pi-worker`.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/pi-context-load.mjs`, lines 1-32

```js
/**
 * @module packages/nana-pack/lib/pi-context-load.mjs
 * @purpose Measure the context files pi would load for a child without changing its delivery.
 * @inputs Actual child cwd, environment and pi arguments, plus an optional package locator and module importer.
 * @outputs Ordered contextPart measurements and piVersion, or one disabled/unavailable part.
 * @effects disk (locates pi, imports its public entry and calls its context file loader)
 * @errors Never throws; lookup, import, export and loader failures become content-free unavailable parts.
 */
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { piAgentDir } from './agent-dir.mjs';
import { contextPart } from './context-load-log.mjs';
import { locatePiPackage } from './pi-package.mjs';

export async function piContextLoad({ cwd, env, args, locate = locatePiPackage, importModule = url => import(url) }) {
  let piVersion = null;
  const unavailable = reason => ({ piVersion, parts: [contextPart(`context files: unavailable (${reason})`, 'pi', '')] });
  try {
    const located = locate({ env, cwd });
    piVersion = located.packageJson?.version ?? null;
    if (args.some(arg => arg === '--no-context-files' || arg === '-nc')) return { piVersion, parts: [contextPart('context files: disabled (-nc)', 'argv', '')] };
    if (located.refused) return unavailable(located.refused);
    let pi;
    try { pi = await importModule(pathToFileURL(join(located.packageDir, 'dist', 'index.js')).href); }
    catch { return unavailable('pi entry import failed'); }
    if (typeof pi.loadProjectContextFiles !== 'function') return unavailable('missing loadProjectContextFiles export');
    try {
      const files = await pi.loadProjectContextFiles({ cwd, agentDir: piAgentDir({ env, cwd }) });
      return { piVersion, parts: files.map(file => contextPart('context file', file.path, file.content)) };
    } catch { return unavailable('loadProjectContextFiles failed'); }
  } catch { return unavailable('pi context lookup failed'); }
}
```

`packages/nana-pack/bin/pi-review.mjs`, lines 204-253

```js
  const childArgs = [...w.ownArgs];
  const treeIndex = childArgs.indexOf('--tree');
  if (treeIndex >= 0) childArgs[treeIndex + 1] = tempRoot;
  else childArgs.push('--tree', tempRoot);
  const revisionIndex = childArgs.indexOf('--revision');
  if (revisionIndex >= 0) childArgs[revisionIndex + 1] = sourceScope.head;
  else childArgs.push('--revision', sourceScope.head);
  const outIndex = childArgs.indexOf('--out');
  childArgs[outIndex + 1] = outPath;
  w.outPath = outPath;
  if (setupSignal) throw new Error(`aborted by ${setupSignal} while preparing the immutable checkout`);
  const adm = admit(childArgs, { launcher: 'pi-review', cwd: process.cwd(), provider: piOption(w.piArgs, '--provider'), model: piOption(w.piArgs, '--model', '-m'), attempts: w.retries + 1 });
  if (!adm.ok) throw new Error(adm.message);
  admittedId = adm.id;
  process.stderr.write(`pi-review: ${adm.note}\n`);
  if (adm.warning) process.stderr.write(`pi-review: WARNING: ${adm.warning}\n`);

  const suppliedParts = [];
  let reviewBrief = '';
  for (let i=0;i<w.piArgs.length;i++) {
    if (w.piArgs[i] !== '--append-system-prompt' && !w.piArgs[i].startsWith('--append-system-prompt=')) continue;
    const value = piOption(w.piArgs.slice(i), '--append-system-prompt');
    let text = value, file = null;
    try { const candidate = resolve(sourceRoot, value); if (statSync(candidate).isFile()) { text = readFileSync(candidate,'utf8'); file = candidate; } } catch {}
    const isBrief = file !== null && !reviewBrief && readBrief(text).feature;
    if (isBrief) reviewBrief = text;
    suppliedParts.push(contextPart(isBrief ? 'brief' : 'append', file ?? 'argv', text));
    if (w.piArgs[i] === '--append-system-prompt') i++;
  }
  const knownBugs = reviewKnownBugSection(tempRoot, movement, reviewBrief);
  let knownBugPrompt = null;
  if (knownBugs.text !== null) {
    movementFolder ??= mkdtempSync(join(tmpdir(), MOVEMENT_FOLDER_PREFIX));
    knownBugPrompt = join(movementFolder, 'known-bugs.md');
    writeFileSync(knownBugPrompt, knownBugs.text);
  }
  const parts = [...suppliedParts, ...knownBugs.parts, contextPart('standard', reviewStandard.path, reviewStandardText)];
  if (movement !== null) parts.push(contextPart('movement', sourceRoot, movement));
  const childEnv = { ...process.env, ...REVIEWER_CHILD_ENV, NANA_REVIEW_ROOT: tempRoot, ...credentialStripEnv(process.env) };
  const measured = await piContextLoad({ cwd: tempRootReal, env: childEnv, args: w.piArgs });
  parts.push(...measured.parts);
  const onSpawn = () => appendContextLoad({ launcher: 'pi-review', role: 'reviewer', slot: optionValue('--role') === 'land' ? 'land' : 'reviewer', runtime: 'pi', piVersion: measured.piVersion, model: piOption(w.piArgs,'--model','-m'), cwd: tempRootReal, item: optionValue('--item'), parts });
  const stopHeartbeat = startHeartbeat(adm.res); // a live, renewing review never loses its reservation
  let r;
  try {
    r = await runWatchdog('pi-review', { ...w, cwd: tempRoot, piArgs: [...w.piArgs, '--append-system-prompt', `Your cwd is an immutable checkout of revision ${sourceRevision} at ${tempRoot}; read files there, not in other worktrees`, '--append-system-prompt', reviewStandardText, ...(movementPrompt === null ? [] : ['--append-system-prompt', movementPrompt]), ...(knownBugPrompt === null ? [] : ['--append-system-prompt', knownBugPrompt])], onSpawn, childEnv, accept: reviewShaped });
  } finally {
    stopHeartbeat();
    if (!r?.ok) release(adm.id);
  }
```
