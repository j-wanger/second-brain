This is the merge half of a land helper. `runLand` checks that a reviewed integration worktree (`tree`) can fast-forward the `main` checkout, verifies each `--reviewed <sha>=<item>` pair against LAND verdicts in a user-level review ledger, prints a `not reviewed:` line naming the commits in the land that no reviewed revision covers, runs the suite, rechecks both checkouts and then merges with `--ff-only`. The seat reads that line to decide whether more review is needed.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/bin/nana-land.mjs` lines 17-33

```js
const gitDefault = (cwd, args) => spawnSync("git", args, { cwd, encoding: "utf8", maxBuffer: 16 * 1024 * 1024 });
const commandDefault = (command, cwd) => spawnSync(command, { cwd, shell: true, encoding: "utf8", maxBuffer: 16 * 1024 * 1024 });
const resultText = (r) => `${r.stdout ?? ""}${r.stderr ?? ""}`;
const git = (runner, cwd, ...args) => {
	const r = runner(cwd, args);
	if (r.error || r.status !== 0) throw new Error(`git ${args.join(" ")} failed in ${cwd} (exit ${r.status ?? r.signal ?? "unknown"}): ${(r.stderr ?? r.error?.message ?? "").trim()}`);
	return (r.stdout ?? "").trim();
};
const assertCleanTracked = (runner, cwd, label) => {
	const r = runner(cwd, ["diff", "--quiet", "HEAD", "--"]);
	if (r.error || r.status !== 0) throw new Error(`${label} has tracked changes (git diff exit ${r.status ?? r.signal ?? "unknown"})`);
};
const isAncestor = (runner, ancestor, descendent, cwd) => {
	const r = runner(cwd, ["merge-base", "--is-ancestor", ancestor, descendent]);
	if (r.error || r.status === null) throw new Error(`git ancestor check failed: ${r.error?.message ?? r.signal ?? "unknown"}`);
	return r.status === 0;
};
```

`packages/nana-pack/bin/nana-land.mjs` lines 69-118

```js
/** Run a fail-closed merge; runGit and runCommand are injectable for controlled callers and tests. */
export function runLand({ tree, main, suite, reviewed = [], exempt, home = os.homedir(), runGit = gitDefault, runCommand = commandDefault, readLedger = readRounds, now = new Date() }) {
	try {
		if (exempt !== undefined) {
			exempt = typeof exempt === "string" ? exempt.trim() : "";
			if (!exempt) throw new Error("--exempt needs a nonblank reason");
			if (reviewed.length) throw new Error("--exempt and --reviewed cannot be combined");
		} else if (!reviewed.length) throw new Error("merge requires --reviewed or --exempt");
		tree = path.resolve(tree); main = path.resolve(main);
		if (git(runGit, main, "branch", "--show-current") !== "main") throw new Error("main checkout is not on branch main");
		assertCleanTracked(runGit, main, "main checkout");
		assertCleanTracked(runGit, tree, "source tree");
		const capturedMain = git(runGit, main, "rev-parse", "refs/heads/main");
		const tip = git(runGit, tree, "rev-parse", "HEAD^{commit}");
		if (!isAncestor(runGit, capturedMain, tip, main)) throw new Error("main is not an ancestor of the source tip; fast-forward is impossible");
		const reviewRefs = [];
		if (!exempt) {
			for (const { sha, item } of reviewedPairs(reviewed)) {
				if (!/^[0-9a-f]{40,64}$/i.test(sha)) throw new Error(`review revision ${sha} is not a plain commit SHA`);
				if (sha.includes("+snap:")) throw new Error(`review revision ${sha} is a snapshot, not a plain commit`);
				const type = git(runGit, tree, "cat-file", "-t", sha);
				if (type !== "commit") throw new Error(`review revision ${sha} is not a commit`);
				if (!isAncestor(runGit, sha, tip, tree)) throw new Error(`review revision ${sha} is not an ancestor of source tip`);
				const common = git(runGit, tree, "rev-parse", "--git-common-dir");
				const repo = `git:${realpathSync(path.resolve(tree, common))}`;
				const rounds = readLedger(home, { repo, item });
				if (!rounds.some((round) => round.revision === sha && round.verdict === "LAND" && round.unverified !== true)) throw new Error(`no verified LAND review for item ${item} at revision ${sha}`);
				reviewRefs.push(sha);
			}
		}
		const unreviewed = reviewRefs.length ? git(runGit, tree, "rev-list", tip, "--not", ...reviewRefs).split(/\r?\n/).filter(Boolean) : [];
		const notReviewedText = unreviewed.length ? `not reviewed: ${unreviewed.join(", ")}\n` : "";
		const suiteResult = runCommand(suite, tree);
		const suiteCode = suiteResult.status ?? (suiteResult.signal ? 128 : 1);
		if (suiteResult.error || suiteCode !== 0) return { code: 1, text: `${notReviewedText}suite failed (exit ${suiteResult.status ?? suiteResult.signal ?? "unknown"})\n${resultText(suiteResult)}` };
		if (git(runGit, main, "branch", "--show-current") !== "main") throw new Error("main checkout is not on branch main immediately before merge");
		assertCleanTracked(runGit, main, "main checkout");
		if (git(runGit, main, "rev-parse", "HEAD") !== capturedMain) throw new Error("main checkout HEAD changed during suite");
		assertCleanTracked(runGit, tree, "source tree");
		if (git(runGit, tree, "rev-parse", "HEAD^{commit}") !== tip) throw new Error("source tip changed during suite");
		git(runGit, main, "merge", "--ff-only", tip);
		if (git(runGit, main, "branch", "--show-current") !== "main") throw new Error("main checkout switched away from branch main during merge");
		if (git(runGit, main, "rev-parse", "refs/heads/main") !== tip) throw new Error("main ref does not equal landed tip after merge");
		assertCleanTracked(runGit, main, "main checkout after merge");
		if (!isAncestor(runGit, tip, "refs/heads/main", main)) throw new Error("containment check failed: landed tip is not an ancestor of main");
		const date = now.toISOString().slice(0, 10);
		const archive = `Session archive stub: ${date} — lane ${path.basename(tree)}${reviewRefs.length ? ` — reviewed ${reviewRefs.map((r) => r.slice(0, 12)).join(", ")}` : ""}${exempt ? ` — exempt: ${exempt}` : ""}.`;
		return { code: 0, text: `${notReviewedText}push command: git push\n${archive}\nHANDOFF Landed: ${date} — ${path.basename(tree)} — landed ${tip.slice(0, 12)}.\n` };
	} catch (error) { return { code: 1, text: `refused: ${error.message}\n` }; }
}
```
