`review-ledger run` is the review round cap for hand-rolled launchers: it reserves a review round, runs an arbitrary reviewer command (typically the `pi` CLI or the Claude Code `claude` CLI) with the reviewed tree as cwd, captures its stdout, and records the verdict. Reviewer children must not be able to obtain git credentials through git's credential-helper dispatch; `credentialStripEnv` (not shown) returns environment entries (git config overrides and askpass settings) intended to disable that dispatch. `REVIEWER_CHILD_ENV` marks the child's role.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/bin/review-ledger.mjs`, lines 32-44

```js
import { spawn } from 'node:child_process';
import { lstatSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join, resolve } from 'node:path';
import {
  admit, canonicalItem, complete, KEEP_MOVEMENT_FILE_NAME, KEEP_NAME_HASH_CHARS, project, readRounds, release, repoKeyOf,
  reviewTextEvidence, SLUG_MAX, startHeartbeat,
} from './review-round.mjs';
import { reviewMovementSection, notComputedReason } from '../lib/review-movement.mjs';
import { reviewShaped } from './review-shape.mjs';
import { reviewLaunch } from './review-launch.mjs';
import { REVIEWER_CHILD_ENV } from './worker-config.mjs';
import { credentialStripEnv } from '../lib/credential-strip.mjs';
```

`packages/nana-pack/bin/review-ledger.mjs`, lines 143-191

```js
if (!own.includes('--out') || !child.length) die('run needs --out <file> and -- <cmd...>');

const childOption = (name) => {
  const eq = child.find((x) => x.startsWith(`${name}=`));
  if (eq) return eq.slice(name.length + 1);
  const i = child.indexOf(name);
  return i >= 0 ? child[i + 1] : null;
};
const adm = admit(own, { launcher: 'review-ledger run', provider: childOption('--provider'), model: childOption('--model'), attempts: 1 });
if (!adm.ok) die(adm.message);
process.stderr.write(`review-ledger: ${adm.note}\n`);
if (adm.warning) process.stderr.write(`review-ledger: WARNING: ${adm.warning}\n`);
const out = adm.res.out;
const cannotStart = (reason) => {
  release(adm.id);
  const line = `cannot start ${child[0] || '""'}: ${reason}`;
  try { writeFileSync(out, `${line}\n`); } catch { /* best effort; stderr remains authoritative */ }
  die(line);
};
const launch = reviewLaunch(child, { cwd: adm.res.cwd });
if (launch.refused) cannotStart(launch.refused);
// async spawn so the heartbeat keeps renewing the reservation while the review runs (sol r2 #15)
const stopHeartbeat = startHeartbeat(adm.res);
const chunks = [];
let k;
try {
  k = spawn(launch.command, launch.args, { ...launch.options, cwd: adm.res.cwd, stdio: ['inherit', 'pipe', 'inherit'], env: { ...process.env, ...REVIEWER_CHILD_ENV, ...credentialStripEnv(process.env) } });
} catch (e) {
  stopHeartbeat();
  cannotStart(e.code ?? e.message);
}
const r = await new Promise((done) => {
  k.stdout.on('data', (c) => chunks.push(c));
  k.on('error', (error) => done({ status: null, error, stdout: Buffer.concat(chunks).toString('utf8') }));
  k.on('close', (status, signal) => done({ status, signal, stdout: Buffer.concat(chunks).toString('utf8') }));
});
stopHeartbeat();
if (r.error) cannotStart(r.error.code ?? r.error.message);
const text = r.stdout ?? '';
try { writeFileSync(out, text); } catch (e) { release(adm.id); die(`cannot write ${out}: ${e.message} — reservation returned`); }
if (r.status === 0 && text.trim() && reviewShaped(text)) {
  const c = complete(adm.res, out, { attempts: 1, text });
  if (!c.ok) die(`review written to ${out}, but ${c.message}`);
  if (c.unread) die(c.unread);
  process.stderr.write(`review-ledger: verdict recorded for item ${adm.res.item} (round ${c.round}; ${out})\n`);
  process.exit(0);
}
release(adm.id);
die(`no verdict (exit ${r.status ?? r.signal ?? r.error?.code}; ${text.length} chars) — reservation returned, no round consumed`);
```
