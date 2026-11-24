This is a liveness watchdog that runs a model CLI (`pi`) as a child process for an automated reviewer/builder. Because the child can hang forever with no request timeout, the watchdog polls the child's CPU time and kills and retries an attempt whose CPU time stays flat for `--stall-secs`. It runs on macOS, Linux and Windows.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/bin/pi-watchdog.mjs` lines 127-242

```js
// CPU-time (seconds) of a pid via `ps -o time=` (mm:ss or hh:mm:ss). 0 if gone.
function cpuSeconds(pid) {
  try {
    if (process.platform === 'win32') {
      const raw = execSync(`powershell -NoProfile -Command \"(Get-Process -Id ${pid}).CPU\"`, { encoding: 'utf8' }).trim();
      const seconds = Number(raw);
      return Number.isFinite(seconds) ? seconds : 0;
    }
    const raw = execSync(`ps -o time= -p ${pid}`, { encoding: 'utf8' }).trim();
    if (!raw) return 0;
    const parts = raw.split(':').map(Number);
    return parts.reduce((acc, n) => acc * 60 + n, 0);
  } catch {
    return 0;
  }
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// SIGKILL the child's whole PROCESS GROUP (not just the pi pid): a stalled pi may hold the
// bad socket in a grandchild that would otherwise orphan and accumulate across retries —
// exactly the failure mode this tool exists for. `detached:true` makes pi a group leader.
function killGroup(child, signal = 'SIGKILL') {
  if (process.platform === 'win32') {
    try { execSync(`taskkill /T /F /PID ${child.pid}`, { stdio: 'ignore' }); } catch { /* tree already gone */ }
  } else {
    try { process.kill(-child.pid, signal); } catch { /* group already gone */ }
    try { child.kill(signal); } catch { /* already dead */ }
  }
}

const nonEmpty = () => true;

async function runOnce(tag, { piArgs, stallSecs, pollSecs, cwd, accept = nonEmpty, childEnv = {}, maxSecs }, attempt, onChild, interrupted, signalWait, startedAt) {
  const tmp = join(mkdtempSync(join(tmpdir(), 'pi-review-')), 'out.txt');
  const fd = openSync(tmp, 'w'); // 'w' truncates; stdio writes go here
  // Fresh session each attempt (a stalled session id can re-stall): append a per-attempt --name.
  const args = [...piArgs, '--name', `${tag}-a${attempt}-${Date.now() % 100000}`];
  const launch = piLaunch(args, { cwd });
  if (launch.refused) {
    // Nothing started: close and remove the capture dir, and report it as a failed attempt, the
    // same way today's spawn ENOENT is — a refusal is retried, named, every time (residual, not a
    // regression; see pack README and REQUIREMENTS.md R-1125's evidence note).
    try { closeSync(fd); } catch { /* already closed */ }
    try { rmSync(dirname(tmp), { recursive: true, force: true }); } catch { /* best-effort cleanup */ }
    process.stderr.write(`[${tag}] pi launch refused: ${launch.refused}\n`);
    return { ok: false, text: `pi launch refused: ${launch.refused}` };
  }
  // NANA_HANDOFF=off: a watchdog child is a NON-WRITER — it neither picks up nor writes the
  // nana handoff (L3; the role comes from this explicit marker, never the tool list).
  const child = spawn(launch.command, launch.args, { cwd, stdio: ['ignore', fd, fd], detached: true, env: { ...process.env, NANA_HANDOFF: 'off', ...childEnv } });

  let spawnErr = null;
  onChild(child);
  // `ended` is settled by the child's own 'exit' or 'error' event, registered before the poll
  // loop starts — so a poll never misses it, unlike a 'close' listener added only after a wake
  // (R-1393/R-1395: that listener could attach AFTER 'close' already fired for a signal-killed
  // child, leaving the await unsettled forever — pi-review's exit 13).
  let notifyEnded;
  const ended = new Promise((resolve) => { notifyEnded = resolve; });
  child.on('exit', () => notifyEnded());
  child.on('error', (e) => { spawnErr = e; notifyEnded(); }); // e.g. ENOENT if pi not on PATH — no uncaught throw

  const cleanupCapture = () => {
    try { rmSync(dirname(tmp), { recursive: true, force: true }); } catch { /* best-effort cleanup */ }
  };
  const readOut = () => {
    try { closeSync(fd); } catch { /* already closed */ }
    try { return existsSync(tmp) ? readFileSync(tmp, 'utf8') : ''; }
    finally { cleanupCapture(); }
  };
  let lastCpu = -1, flatPolls = 0;
  const maxFlat = Math.max(1, Math.ceil(stallSecs / pollSecs));
  while (true) {
    const remainingMs = maxSecs ? Math.max(0, maxSecs * 1000 - (Date.now() - startedAt)) : pollSecs * 1000;
    // R-1390/R-1391/R-1392: `ended` races the poll timer so an attempt closes as soon as pi
    // exits, not at the next tick; the timer is cleared either way — pi-review exits on its
    // own, so an uncleared timer would keep the event loop (and pi-review) alive for the rest
    // of the poll interval.
    let timer;
    const timerDone = new Promise((r) => { timer = setTimeout(r, Math.min(pollSecs * 1000, remainingMs)); });
    await Promise.race([timerDone, signalWait, ended]);
    clearTimeout(timer);
    if (spawnErr) {
      try { closeSync(fd); } catch { /* already closed */ }
      cleanupCapture();
      return { ok: false, text: `pi spawn failed: ${spawnErr.message}` };
    }
    if (interrupted()) {
      killGroup(child, 'SIGKILL');
      await new Promise((r) => (child.exitCode !== null || child.signalCode !== null ? r() : child.once('close', r)));
      return { ok: false, text: readOut(), signal: interrupted() };
    }
    if (child.exitCode !== null || child.signalCode !== null) break; // exited
    if (maxSecs && Date.now() - startedAt >= maxSecs * 1000) {
      process.stderr.write(`[${tag}] FAILED: wall-clock ceiling ${maxSecs}s reached — killing process group\n`);
      killGroup(child);
      await new Promise((r) => (child.exitCode !== null || child.signalCode !== null ? r() : child.once('close', r)));
      return { ok: false, text: readOut(), ceiling: true };
    }
    const cpu = cpuSeconds(child.pid);
    if (cpu === lastCpu) flatPolls++; else flatPolls = 0;
    lastCpu = cpu;
    process.stderr.write(`  [${tag} a${attempt}] cpu=${cpu}s flat=${flatPolls}/${maxFlat}\n`);
    if (flatPolls >= maxFlat) {
      process.stderr.write(`  [${tag} a${attempt}] STALL (${stallSecs}s flat CPU) — killing group\n`);
      killGroup(child);
      await sleep(1000);
      return { ok: false, text: readOut() };
    }
  }
  // Child exited on its own — `ended` is already settled (that's why the loop broke); read output.
  await ended;
  const text = readOut();
  return { ok: child.exitCode === 0 && text.trim() !== '' && accept(text), text };
}
```
