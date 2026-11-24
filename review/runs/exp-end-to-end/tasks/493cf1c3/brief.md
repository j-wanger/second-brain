This is the liveness watchdog that launches a coding-agent child process (`pi`) for builders and reviewers, polls the child's CPU time, and kills and retries an attempt whose CPU stays flat for too long. It runs on macOS, Linux and native Windows; a builder's watchdog is started from inside that lane's working folder, and lane folders are removed when the build ends.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/bin/pi-watchdog.mjs` lines 130-265

```js
// CPU-time (seconds) of a pid via a whole TimeSpan tick count on win32 or ps time elsewhere.
function cpuSeconds(pid) {
  try {
    const raw = process.platform === 'win32'
      ? execSync(`powershell -NoProfile -Command \"(Get-Process -Id ${pid}).TotalProcessorTime.Ticks\"`, { encoding: 'utf8' })
      : execSync(`ps -o time= -p ${pid}`, { encoding: 'utf8' });
    return parseCpuSample(raw);
  } catch {
    return null;
  }
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// SIGKILL the child's whole PROCESS GROUP (not just the pi pid): a stalled pi may hold the
// bad socket in a grandchild that would otherwise orphan and accumulate across retries —
// exactly the failure mode this tool exists for. `detached:true` makes POSIX children group leaders;
// Windows uses taskkill on the pid and needs no detached process group.
function killGroup(child, signal = 'SIGKILL') {
  killProcessTree(child?.pid, { signal });
  if (process.platform !== 'win32') try { child.kill(signal); } catch { /* already dead */ }
}

const nonEmpty = () => true;

async function runOnce(tag, opts, attempt, onChild, interrupted, signalWait, startedAt) {
  const { piArgs, stallSecs, pollSecs, cwd, accept = nonEmpty, childEnv = {}, maxSecs } = opts;
  const tmp = join(mkdtempSync(join(opts.captureRoot ?? tmpdir(), 'pi-review-')), 'out.txt');
  const fd = openSync(tmp, 'w'); // 'w' truncates; stdio writes go here
  // Fresh session for retries; an explicit sessionFile continues the completed attempt.
  const args = opts.sessionFile ? [...piArgs] : [...piArgs, '--name', `${tag}-a${attempt}-${Date.now() % 100000}`];
  let sessionFile = opts.sessionFile, sessionReason;
  if (opts.contextLoad && !sessionFile) {
    try {
      const stamp = `${new Date().toISOString().replace(/[:.]/g, '-')}_${randomUUID()}`;
      const folder = buildSessionDir(cwd, childEnv.PI_CODING_AGENT_SESSION_DIR ?? process.env.PI_CODING_AGENT_SESSION_DIR);
      mkdirSync(folder, { recursive: true });
      sessionFile = join(folder, `${stamp}.jsonl`);
      args.push('--session', sessionFile);
    } catch { sessionReason = 'attempt session directory unavailable'; }
  }
  if (opts.sessionFile) args.push('--session', opts.sessionFile);
  try {
  const launcher = opts.launch ?? piLaunch;
  const launch = launcher(args, { cwd });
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
  const child = spawn(launch.command, launch.args, { ...launch.options, cwd, stdio: ['ignore', fd, fd], detached: launch.options?.detached ?? true, env: { ...process.env, NANA_HANDOFF: 'off', ...childEnv } });

  let spawnErr = null;
  onChild(child);
  try { opts.onSpawn?.(child); } catch { /* a missing identity record leaves conservative hard-kill behaviour */ }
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
    await new Promise((r) => setImmediate(r));
    if (child.exitCode !== null || child.signalCode !== null) break;
    if (cpu === null) {
      flatPolls++;
      process.stderr.write(`  [${tag} a${attempt}] cpu=unreadable flat=${flatPolls}/${maxFlat}\n`);
    } else {
      if (cpu === lastCpu) flatPolls++; else flatPolls = 0;
      lastCpu = cpu;
      process.stderr.write(`  [${tag} a${attempt}] cpu=${cpu}s flat=${flatPolls}/${maxFlat}\n`);
    }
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
  return { ok: child.exitCode === 0 && text.trim() !== '' && accept(text), text, ...(sessionFile ? { sessionFile } : {}) };
  } finally {
    if (opts.contextLoad) {
      try { await appendPiSessionLoad(opts.contextLoad, { sessionFile, attempt, reason: sessionReason, cwd, env: { ...process.env, ...childEnv } }); }
      catch { /* Logging must never change launch success or retry behaviour. */ }
    }
  }
}
```
