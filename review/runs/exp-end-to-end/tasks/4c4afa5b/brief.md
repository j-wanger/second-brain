This is the merge half of a land helper that runs on macOS, Windows and Linux. `runLand` lands a reviewed integration worktree (`--tree`) into the `main` checkout by fast-forward, but only when every named reviewed revision has a verified version-2 LAND round, no non-LAND verdict exists for it, and no review of it is in flight. Round and reservation records are written to a user-level ledger by separate review launchers (`pi-review`, `review-ledger run`), each record carrying `repo`, `item`, `revision` and `verdict`; `withReviewLedgerLock` hands the callback all records under the ledger lock.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/bin/nana-land.mjs` lines 10-34

```js
import { spawnSync } from "node:child_process";
import { realpathSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { canonicalItem, withReviewLedgerLock } from "./review-round.mjs";
import { releaseStatus } from "../lib/release-status.mjs";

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

`packages/nana-pack/bin/nana-land.mjs` lines 65-127

```js
/** Run a fail-closed merge; runGit and runCommand are injectable for controlled callers and tests. */
export function runLand({ tree, main, suite, reviewed = [], home = os.homedir(), runGit = gitDefault, runCommand = commandDefault, withReviewLedgerLock: lockReviews = withReviewLedgerLock, readReleaseStatus = releaseStatus }) {
	try {
		tree = path.resolve(tree); main = path.resolve(main);
		const treeCommon = git(runGit, tree, "rev-parse", "--git-common-dir");
		const mainCommon = git(runGit, main, "rev-parse", "--git-common-dir");
		if (realpathSync(path.resolve(tree, treeCommon)) !== realpathSync(path.resolve(main, mainCommon))) throw new Error("--tree and --main must share one git repository");
		if (git(runGit, main, "branch", "--show-current") !== "main") throw new Error("main checkout is not on branch main");
		assertCleanTracked(runGit, main, "main checkout");
		assertCleanTracked(runGit, tree, "source tree");
		const capturedMain = git(runGit, main, "rev-parse", "refs/heads/main");
		const tip = git(runGit, tree, "rev-parse", "HEAD^{commit}");
		if (!isAncestor(runGit, capturedMain, tip, main)) throw new Error("main is not an ancestor of the source tip; fast-forward is impossible");
		const repo = `git:${realpathSync(path.resolve(tree, treeCommon))}`;
		const refs = reviewedPairs(reviewed).map(({ sha, item }) => {
			if (!/^[0-9a-f]{40,64}$/i.test(sha)) throw new Error(`review revision ${sha} is not a plain commit SHA`);
			if (git(runGit, tree, "cat-file", "-t", sha) !== "commit") throw new Error(`review revision ${sha} is not a plain commit SHA`);
			const canonicalSha = git(runGit, tree, "rev-parse", "--verify", `${sha}^{commit}`).toLowerCase();
			const canonical = canonicalItem(item);
			if (!isAncestor(runGit, canonicalSha, tip, tree)) throw new Error(`review revision ${canonicalSha} is not an ancestor of source tip`);
			return { sha: canonicalSha, item: canonical };
		});
		const reviewRefs = refs.map((r) => r.sha);
		const firstRead = lockReviews(home, ({ rounds, reservations }) => ({ rounds: rounds.filter((r) => r.repo === repo), reservations: reservations.filter((r) => r.repo === repo) }));
		const checkRecords = (rounds, reservations) => {
			for (const { sha, item } of refs) {
				if (!rounds.some((r) => r.v === 2 && r.revision === sha && r.item === item && r.verdict === "LAND" && r.unverified !== true)) throw new Error(`no verified version-2 LAND review for item ${item} at revision ${sha}`);
				const bad = rounds.filter((r) => r.unverified !== true && (r.revision === sha || r.head === sha) && Object.hasOwn(r, "verdict") && r.verdict !== "LAND");
				if (bad.length) throw new Error(`non-LAND verdict record(s) for ${sha}: ${bad.map((r) => `${r.item}/${r.revision}/${r.verdict ?? "empty"}`).join(", ")}`);
				const inflight = reservations.filter((r) => r.revision === sha || String(r.revision).split("+snap:")[0] === sha);
				if (inflight.length) throw new Error(`review in flight for ${sha}`);
			}
		};
		checkRecords(firstRead.rounds, firstRead.reservations);
		const unreviewed = git(runGit, tree, "rev-list", tip, "--not", capturedMain, ...reviewRefs).split(/\r?\n/).filter(Boolean);
		if (unreviewed.length) {
			const named = unreviewed.map((sha) => `${sha} ${git(runGit, tree, "show", "-s", "--format=%s", sha)}`);
			throw new Error(`uncovered commits (get it reviewed with a new round on the tip or drop it): ${named.join("; ")}`);
		}
		const suiteResult = runCommand(suite, tree);
		const suiteCode = suiteResult.status ?? (suiteResult.signal ? 128 : 1);
		if (suiteResult.error || suiteCode !== 0) return { code: 1, text: `suite failed (exit ${suiteResult.status ?? suiteResult.signal ?? "unknown"})\n${resultText(suiteResult)}` };
		lockReviews(home, ({ rounds, reservations }) => {
			checkRecords(rounds.filter((r) => r.repo === repo), reservations.filter((r) => r.repo === repo));
			if (git(runGit, main, "branch", "--show-current") !== "main") throw new Error("main checkout is not on branch main immediately before merge");
			assertCleanTracked(runGit, main, "main checkout");
			if (git(runGit, main, "rev-parse", "HEAD") !== capturedMain) throw new Error("main checkout HEAD changed during suite");
			assertCleanTracked(runGit, tree, "source tree");
			if (git(runGit, tree, "rev-parse", "HEAD^{commit}") !== tip) throw new Error("source tip changed during suite");
			git(runGit, main, "merge", "--ff-only", tip);
			if (git(runGit, main, "branch", "--show-current") !== "main") throw new Error("main checkout switched away from branch main during merge");
			if (git(runGit, main, "rev-parse", "refs/heads/main") !== tip) throw new Error("main ref does not equal landed tip after merge");
		});
		if (git(runGit, main, "branch", "--show-current") !== "main") throw new Error("main checkout is not on branch main after merge");
		if (git(runGit, main, "rev-parse", "refs/heads/main") !== tip) throw new Error("main ref does not equal landed tip after merge");
		assertCleanTracked(runGit, main, "main checkout after merge");
		if (!isAncestor(runGit, tip, "refs/heads/main", main)) throw new Error("containment check failed: landed tip is not an ancestor of main");
		let releaseLine;
		try { releaseLine = readReleaseStatus({ repo: main, runGit }).line; }
		catch (error) { releaseLine = `release status unavailable (${error?.message ?? "unknown error"})`; }
		return { code: 0, text: `push command: git push\nrelease status: ${releaseLine}\n` };
	} catch (error) { return { code: 1, text: `refused: ${error.message}\n` }; }
}
```
