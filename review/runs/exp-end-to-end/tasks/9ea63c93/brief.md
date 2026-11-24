This code cuts releases of a project template repository (rendered by Copier from `templates/` and `copier.yml`). `runRelease` takes a commit already on origin/main, decides whether the template surface needs a new release since the newest plain `vX.Y.Z` tag, runs an acceptance gate that renders and checks the templates, and then creates (and optionally pushes) the next annotated patch tag. The shared release-status module supplies the surface paths and tag selection.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/release-status.mjs` lines 9-40

```js
import { spawnSync } from "node:child_process";

/** Copier source: root copier.yml, `_subdirectory: templates/{{ language }}/template`, shared seeds included from templates/_shared. */
export const RELEASE_SURFACE = ["templates", "copier.yml"];
/** R-740 says latest v* tag; Copier get_latest_tag skips prereleases and sorts by PEP 440, 2026-10-08. */
export const RELEASE_TAG_PATTERN = /^v\d+\.\d+\.\d+$/;
/** contract (R-585): compare the primary local branch main, 2026-10-08. */
export const RELEASE_BRANCH_REF = "refs/heads/main";
/** contract (R-585): compare its local origin/main tracking ref, 2026-10-08. */
export const RELEASE_REMOTE_REF = "refs/remotes/origin/main";

const defaultRunGit = (cwd, args) => spawnSync("git", args, { cwd, encoding: "utf8", maxBuffer: 1024 * 1024 });

/** Select the first plain release tag from Git's version-sorted tag names. */
export function selectReleaseTag(tags) {
	const numeric = tags.filter((tag) => RELEASE_TAG_PATTERN.test(tag));
	numeric.sort((left, right) => {
		const a = left.slice(1).split(".").map(Number);
		const b = right.slice(1).split(".").map(Number);
		for (let index = 0; index < a.length; index++) if (a[index] !== b[index]) return b[index] - a[index];
		return 0;
	});
	return numeric[0] ?? null;
}

/** Parse a successful Git commit count. */
export function countTemplateCommits(output) {
	const text = String(output).trim();
	if (!/^\d+$/.test(text)) return null;
	const count = Number(text);
	return Number.isSafeInteger(count) ? count : null;
}
```

`scripts/template-release.mjs` lines 1-62

```js
/**
 * @module scripts/template-release.mjs
 * @purpose Gate a contained template commit before creating or pushing its next annotated version tag.
 * @inputs CLI ref and push option, injectable Git runner, and injectable acceptance gate.
 * @outputs Release status and a process exit code.
 * @effects process (Git and acceptance children), disk (annotated Git tag).
 * @errors Git, containment, gate, tag, or push failures return status 1.
 */
import { spawnSync } from "node:child_process";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { RELEASE_BRANCH_REF, RELEASE_REMOTE_REF, RELEASE_SURFACE, RELEASE_TAG_PATTERN, selectReleaseTag } from "../packages/nana-pack/lib/release-status.mjs";
import { runAcceptance } from "./template-acceptance.mjs";

const defaultGit = (cwd, args) => spawnSync("git", args, { cwd, encoding: "utf8" });
const defaultGate = (cwd, sha) => runAcceptance({ src: cwd, ref: sha });
function call(runGit, repo, args) {
  try { const result = runGit(repo, args); return { ok: result?.status === 0 && !result?.error, out: String(result?.stdout ?? "").trim(), error: result?.stderr || result?.error?.message || "git failed" }; }
  catch (error) { return { ok: false, out: "", error: error?.message ?? "git failed" }; }
}
function cli(argv) {
  let ref = "HEAD", push = false;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--ref" && argv[i + 1]) ref = argv[++i];
    else if (argv[i] === "--push") push = true;
    else throw new Error("usage: template-release.mjs [--ref <rev>] [--push]");
  }
  return { ref, push };
}
export function runRelease({ repo, ref = "HEAD", push = false, runGit = defaultGit, gate = defaultGate, log = console.log }) {
  const resolved = call(runGit, repo, ["rev-parse", "--verify", `${ref}^{commit}`]);
  if (!resolved.ok || !/^[0-9a-f]{40}$/i.test(resolved.out)) { log(`release failed: cannot resolve commit (${resolved.error})`); return 1; }
  const sha = resolved.out;
  const contained = call(runGit, repo, ["merge-base", "--is-ancestor", sha, RELEASE_REMOTE_REF]);
  if (!contained.ok) { log("release refused: commit is not contained in origin/main"); return 1; }
  const tagsAtCommit = call(runGit, repo, ["tag", "--points-at", sha]);
  if (!tagsAtCommit.ok) { log(`release failed: ${tagsAtCommit.error}`); return 1; }
  if (tagsAtCommit.out.split(/\r?\n/).some((tag) => RELEASE_TAG_PATTERN.test(tag))) return 0;
  const tags = call(runGit, repo, ["for-each-ref", "--sort=-v:refname", "--format=%(refname:short)", "refs/tags/v*"]);
  if (!tags.ok) { log(`release failed: ${tags.error}`); return 1; }
  const latest = selectReleaseTag(tags.out.split(/\r?\n/).filter(Boolean));
  if (!latest) { log("release failed: no plain version tag exists"); return 1; }
  const count = call(runGit, repo, ["rev-list", "--count", `${latest}..${sha}`, "--", ...RELEASE_SURFACE]);
  if (!count.ok || !/^\d+$/.test(count.out)) { log("release failed: template commit count unavailable"); return 1; }
  if (Number(count.out) === 0) { log("nothing to release"); return 0; }
  const accepted = gate(repo, sha);
  if (accepted !== 0) { log("release failed: template acceptance gate failed"); return 1; }
  const [major, minor, patch] = latest.slice(1).split(".").map(Number);
  const next = `v${major}.${minor}.${patch + 1}`;
  const tagged = call(runGit, repo, ["tag", "-a", next, sha, "-m", `Release templates ${next}`]);
  if (!tagged.ok) { log(`release failed: could not create ${next} (${tagged.error})`); return 1; }
  if (push) {
    const pushed = call(runGit, repo, ["push", "origin", `refs/tags/${next}`]);
    if (!pushed.ok) { log(`release failed: could not push ${next} (${pushed.error})`); return 1; }
  }
  log(`released ${next} at ${sha}`); return 0;
}
if (process.argv[1] && realpathSync(process.argv[1]) === realpathSync(fileURLToPath(import.meta.url))) {
  try { process.exitCode = runRelease({ repo: process.cwd(), ...cli(process.argv.slice(2)) }); }
  catch (error) { console.error(error.message); process.exitCode = 2; }
}
```
