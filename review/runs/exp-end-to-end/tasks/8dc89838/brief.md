This script writes the runtime map (which tests ran which files) from a coverage run of the test suite. `npm run map:measure` invokes `handMeasure`, which runs the repository's locked suite (`scripts/test-locked.mjs`, which takes a machine-wide suite lock, starts the test runner and its worker processes, and writes the runtime data when the run completes) with the land-path environment set. `measure` is an older injectable runner kept for unit tests.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`scripts/runtime-measure.mjs` lines 16-58

```js
import { spawn, spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";
import { fileURLToPath } from "node:url";

import {
	COMPLETION_FILE,
	COVERAGE_ENV,
	COVERAGE_PREFIX,
	RECORD_FILE,
	RUNTIME_SCHEMA,
	STOP_SIGNALS,
	STOP_WAIT_MS,
	TREE_LIST,
} from "../packages/nana-pack/lib/runtime-map-config.mjs";
import { dataPath, hashFile } from "../packages/nana-pack/lib/runtime-map.mjs";
import { DIRTY_COUNT_ENV, HAND_MEASURE_ENV, LAND_TIP_ENV } from "../packages/nana-pack/lib/land-config.mjs";

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

/** Every file git tracks in `root`, repo-relative POSIX paths. */
export function trackedFiles(root, { git = (args) => spawnSync("git", args, { encoding: "utf8", cwd: root }) } = {}) {
	const r = git(["ls-files"]);
	if (r.status !== 0) throw new Error(`git ls-files failed in ${root}: ${(r.stderr ?? "").trim()}`);
	return r.stdout.split("\n").filter(Boolean);
}

/** The default suite: test-locked, no filter argument, the coverage knob pointed at `coverageDir`. */
export function suiteCommand(root, env, coverageDir) {
	return {
		command: process.execPath,
		args: [path.join(root, "scripts", "test.mjs")],
		options: { cwd: root, env: { ...env, [COVERAGE_ENV]: coverageDir }, stdio: "inherit" },
	};
}

function defaultStart({ root, env, coverageDir }) {
	const spec = suiteCommand(root, env, coverageDir);
	return spawn(spec.command, spec.args, spec.options);
}
```

`scripts/runtime-measure.mjs` lines 101-153

```js
/** pid -> {ppid, pgid} from a `ps -A -o pid=,ppid=,pgid=`-shaped listing. */
function parseTree(output) {
	const procs = new Map();
	for (const line of output.split("\n")) {
		const m = /^\s*(\d+)\s+(\d+)\s+(\d+)\s*$/.exec(line);
		if (m) procs.set(Number(m[1]), { ppid: Number(m[2]), pgid: Number(m[3]) });
	}
	return procs;
}

/** `rootPid` and every process reachable by following parent links down from it. */
function descendantsOf(rootPid, procs) {
	const children = new Map();
	for (const [pid, info] of procs) {
		if (!children.has(info.ppid)) children.set(info.ppid, []);
		children.get(info.ppid).push(pid);
	}
	const seen = new Set();
	const queue = [rootPid];
	while (queue.length) {
		const pid = queue.shift();
		if (seen.has(pid)) continue;
		seen.add(pid);
		for (const child of children.get(pid) ?? []) queue.push(child);
	}
	return seen;
}

/**
 * End the suite's whole process tree rooted at `rootPid` (R-1277, seat amendment 1): kill by
 * process group every group whose members all lie in the tree, and by pid any tree process
 * whose group also holds a process outside the tree — so a group shared with this command's own
 * caller, which always holds a process outside the tree, is never signalled as a group.
 */
export function killTree(rootPid, { run = (args) => spawnSync(args[0], args.slice(1), { encoding: "utf8" }), kill = process.kill } = {}) {
	const listing = run(TREE_LIST);
	if (listing.status !== 0 || !listing.stdout) return;
	const procs = parseTree(listing.stdout);
	const tree = descendantsOf(rootPid, procs);
	const groupHasOutsider = new Set();
	for (const [pid, info] of procs) if (!tree.has(pid)) groupHasOutsider.add(info.pgid);
	const killedGroups = new Set();
	for (const pid of tree) {
		const info = procs.get(pid);
		if (!info) continue;
		if (groupHasOutsider.has(info.pgid)) {
			try { kill(pid, "SIGKILL"); } catch {}
		} else if (!killedGroups.has(info.pgid)) {
			killedGroups.add(info.pgid);
			try { kill(-info.pgid, "SIGKILL"); } catch {}
		}
	}
}
```

`scripts/runtime-measure.mjs` lines 199-277

```js
/**
 * Legacy injectable coverage runner used by the runtime-map unit tests. Production hand measures
 * enter through handMeasure below, so run and write still share buildRuntimeData/writeRuntimeData.
 */
export async function measure({
	root = ROOT,
	env = process.env,
	dataFile,
	start = defaultStart,
	onSignal = (sig, handler) => process.on(sig, handler),
	stopWaitMs = STOP_WAIT_MS,
	platform = process.platform,
	run,
	kill = process.kill,
} = {}) {
	const coverageDir = fs.mkdtempSync(path.join(os.tmpdir(), COVERAGE_PREFIX));
	const cleanupCoverage = () => { try { fs.rmSync(coverageDir, { recursive: true, force: true }); } catch {} };

	let stopping = false;
	let stopPromise = null;
	let child;
	let exitResolve;
	const exited = new Promise((resolve) => { exitResolve = resolve; });

	// Runs the tree kill synchronously (before this function's first `await`) so a second
	// signal delivered moments later always finds `stopping` already true. The MAIN flow below
	// awaits `stopPromise` itself before exiting, so cleanup always finishes before the process
	// does — it never races a trailing exit from the caller against this handler's own.
	const stop = () => {
		if (stopping) return; // once or twice (R-1277): the second delivery is a no-op
		stopping = true;
		stopPromise = (async () => {
			if (child?.pid != null) {
				if (platform !== "win32") killTree(child.pid, { run, kill });
				else { try { kill(child.pid, "SIGKILL"); } catch {} }
			}
			await Promise.race([exited, sleep(stopWaitMs)]);
			cleanupCoverage();
		})();
	};
	for (const sig of STOP_SIGNALS) onSignal(sig, stop);

	child = start({ root, env, coverageDir });
	child.once("exit", (code) => exitResolve(code ?? 1));
	child.once("error", () => exitResolve(1));
	const suiteCode = await exited;
	if (stopping) {
		await stopPromise; // let the kill, wait and coverage cleanup finish before exiting
		process.exit(1);
	}

	const built = buildRuntimeData({ root, coverageDir });
	if (!built.ok) {
		cleanupCoverage();
		process.exitCode = suiteCode !== 0 ? suiteCode : 1;
		return;
	}
	writeRuntimeData(built.data, { root, env, dataFile });
	cleanupCoverage();
	process.exitCode = suiteCode;
}

/** Run a hand measure through the same locked land path, stamping HEAD and tracked dirt. */
export function handMeasure({ root = ROOT, env = process.env, testLocked = path.join(ROOT, "scripts", "test-locked.mjs"), run = spawnSync } = {}) {
	const head = spawnSync("git", ["rev-parse", "HEAD^{commit}"], { cwd: root, encoding: "utf8" });
	if (head.status !== 0) return head.status ?? 1;
	const status = spawnSync("git", ["status", "--porcelain=v1", "-z", "--untracked-files=no"], { cwd: root, encoding: "utf8" });
	if (status.status !== 0) return status.status ?? 1;
	const dirty = status.stdout.split("\0").filter(Boolean).length;
	const result = run(process.execPath, [testLocked], {
		cwd: root,
		stdio: "inherit",
		env: { ...env, [LAND_TIP_ENV]: head.stdout.trim(), [DIRTY_COUNT_ENV]: String(dirty), [HAND_MEASURE_ENV]: "1" },
	});
	return result.status ?? (result.signal ? 128 : 1);
}

const invokedDirectly = process.argv[1] && fs.existsSync(process.argv[1]) && fs.realpathSync(process.argv[1]) === fs.realpathSync(fileURLToPath(import.meta.url));
if (invokedDirectly) process.exitCode = handMeasure({ root: ROOT });
```
