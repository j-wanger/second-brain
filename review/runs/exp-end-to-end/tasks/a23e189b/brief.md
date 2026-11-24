This is the CI stage of a land command that fast-forwards a reviewed lane tip onto `main`. When the tip's GitHub CI runs passed, the command may skip running the test suite locally and rely on CI's recorded suite results instead. `changedSuitePaths(diffText)` (in `land-ci.mjs`, not shown) reads a newline-separated list of changed paths and returns `{ ok: false, reason }` (forcing a local suite run) when any listed path is the CI workflow file or the test runner (for example `scripts/test.mjs`), and `{ ok: true }` otherwise; `proveCiSuite` then matches CI's suite records to the passing runs. `git(runner, cwd, ...args)` runs git and returns trimmed stdout.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/bin/nana-land.mjs` lines 140-200

```js
		lifecycle.stage = "ci";
		const remoteNames = git(runGit, main, "remote");
		const hasOrigin = remoteNames.split(/\r?\n/).map((name) => name.trim()).includes(CI_REMOTE);
		const originUrl = hasOrigin ? git(runGit, main, "remote", "get-url", CI_REMOTE) : "";
		const repository = githubRepoOf(originUrl);
		const workflowPaths = repository ? git(runGit, tree, "ls-tree", "-z", "--name-only", tip, "--", `${CI_WORKFLOW_DIR}/`) : "";
		const scope = ciScope({ remoteNames, originUrl, workflowPaths });
		let ciLines = [];
		let ciNote = null;
		let ciReadPassed = false;
		let suiteProof = { ok: false, reason: scope.note };
		if (!scope.applies) {
			lifecycle.ci = "skipped";
			ciNote = `${LAND_NOTE_PREFIX} note: CI not read: ${scope.note}`;
		} else {
			lifecycle.ci = "refused";
			const apiPath = CI_RUNS_PATH.replace("<owner>", scope.repository.owner).replace("<repo>", scope.repository.repo);
			const args = ["api", "--hostname", CI_HOST, `${apiPath}?head_sha=${tip}&per_page=${CI_RUNS_PAGE_SIZE}`];
			const env = ghEnvironment(process.env);
			let response;
			for (let attempt = 0; attempt <= CI_RUN_LIST_RETRIES; attempt++) {
				response = runGh(main, args, { env });
				if (response?.error || response?.status === 0 || response?.signal || !Number.isInteger(response?.status)) break;
			}
			const firstErrorLine = String(response?.stderr ?? "").split(/\r?\n/)[0].trim();
			if (response?.error?.code === "ETIMEDOUT" || response?.signal && response?.status === null) throw new Error(`CI read timed out after ${response?.nanaTimeoutMs ?? CI_READ_TIMEOUT_MS} ms${firstErrorLine ? `: ${firstErrorLine}` : ""}`);
			if (response?.error) {
				if (response.error.code === "ENOENT") throw new Error(`cannot start gh from PATH: ${response.error.message}`);
				throw new Error(`gh could not start: ${response.error.message}`);
			}
			if (response?.status !== 0) throw new Error(`gh CI read failed (exit ${response?.status ?? response?.signal ?? "unknown"})${firstErrorLine ? `: ${firstErrorLine}` : ""}`);
			const verdict = judgeRuns(response.stdout, tip, scope.repository);
			if (!verdict.ok) throw new Error(verdict.message);
			ciLines = verdict.lines;
			ciReadPassed = true;
			lifecycle.ci = "passed";
			lifecycle.ciWaitMs = landCiWaitMs(verdict.runs);
			suiteProof = changedSuitePaths(git(runGit, tree, "diff", "--name-only", capturedMain, tip));
			if (suiteProof.ok) {
				try {
					const budget = budgetedGh({ runGh: (cwd, args, options = {}) => runGh(cwd, args, { ...options, env }), now: recordsNow });
					const records = readCiRecords([tip], { cwd: tree, runGit, runGh: budget.runGh, writeLine: () => {} });
					suiteProof = proveCiSuite({ ...records, budgetStopped: budget.budgetStopped }, verdict.runs, platform);
				} catch { suiteProof = { ok: false, reason: "CI suite records could not be read" }; }
			}
		}
		lifecycle.stage = "suite";
		lifecycle.suite = suiteProof.ok ? "ci" : "local";
		lifecycle.suiteWhy = suiteProof.ok ? null : suiteProof.reason;
		const suiteLine = suiteProof.ok
			? `${SUITE_LINE_PREFIX} ci ${suiteProof.records.map((item) => `run ${item.run.id} attempt ${item.attempt} platform ${platform}`).join("; ")}`
			: `${SUITE_LINE_PREFIX} local ${suiteProof.reason}`;
		let suiteResult = {};
		if (!suiteProof.ok) {
			const suiteStarted = now();
			suiteResult = runCommand(suite, tree, { env: { ...process.env, [LAND_TIP_ENV]: tip } });
			const suiteEnded = now();
			lifecycle.suiteMs = suiteEnded.getTime() - suiteStarted.getTime();
			const suiteCode = suiteResult.status ?? (suiteResult.signal ? 128 : 1);
			if (suiteResult.error || suiteCode !== 0) return { code: 1, text: `suite failed (exit ${suiteResult.status ?? suiteResult.signal ?? "unknown"})\n${resultText(suiteResult)}` };
		}
```
