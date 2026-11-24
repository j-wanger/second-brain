This CLI lifts a project's REQUIREMENTS.md into a capability/feature tree through a mapping file. A dry run prints the plan and proof; `--write` replaces the ledger only after a git gate confirms the ledger (and any mapping file) is tracked and unmodified at HEAD in every worktree, and `--verify <rev>` replays the lift from a revision and compares it with HEAD. The ledger may live in a subfolder of the repository (`--root`), and the tool runs on macOS, Linux and Windows.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`scripts/requirements-lift.mjs`, lines 10-14

```js
import { createHash } from "node:crypto";
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, realpathSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";
```

`scripts/requirements-lift.mjs`, lines 576-771

```js
// ---------------------------------------------------------------------- git gate (R-1164)

function git(cwd, args) { return spawnSync("git", args, { cwd, encoding: "utf8" }); }
function gitClean(cwd, relPath) {
  const lsErr = git(cwd, ["ls-files", "--error-unmatch", "--", relPath]);
  if (lsErr.status === null) return { ok: false, reason: "git is not on PATH" };
  if (lsErr.status !== 0) return { ok: false, reason: `${relPath} is untracked` };
  const diff = git(cwd, ["diff", "--quiet", "HEAD", "--", relPath]);
  if (diff.status === null) return { ok: false, reason: "git is not on PATH" };
  if (diff.status === 128) return { ok: false, reason: "HEAD has no commit yet; commit the ledger first" };
  if (diff.status !== 0) return { ok: false, reason: `${relPath} differs from HEAD` };
  return { ok: true };
}
/** Every non-bare worktree of the repository holding `rootDir`, each checked clean for its own copy of relPath. */
function worktreeScan(rootDir, relPath) {
  const list = git(rootDir, ["worktree", "list", "--porcelain"]);
  if (list.status !== 0) return { ok: false, reason: "git worktree list failed" };
  const dirs = list.stdout.split("\n").filter((l) => l.startsWith("worktree ")).map((l) => l.slice("worktree ".length).trim());
  for (const dir of dirs) {
    const prefix = git(dir, ["rev-parse", "--show-prefix"]).stdout.trim();
    const candidate = join(prefix, relPath).split(sep).join("/");
    const diff = git(dir, ["diff", "--quiet", "HEAD", "--", candidate]);
    if (diff.status === 0) continue;
    const ls = git(dir, ["ls-files", "--error-unmatch", "--", candidate]);
    if (ls.status !== 0) continue; // not tracked in that worktree at all (e.g. a different subfolder) — not this ledger
    return { ok: false, reason: `an uncommitted edit to the ledger sits in worktree ${dir}` };
  }
  return { ok: true };
}

// ---------------------------------------------------------------------- CLI

function usage() {
  console.error("Usage: requirements-lift.mjs --root <dir> [--mapping <file> | --emit-mapping <file>] [--write | --verify <rev>]");
  return 2;
}
function repoRootFor(dir) {
  const r = git(dir, ["rev-parse", "--show-toplevel"]);
  return r.status === 0 ? r.stdout.trim() : null;
}

export function main(argv = process.argv.slice(2)) {
  const args = { root: null, mapping: null, emitMapping: null, write: false, verify: null };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--root") args.root = argv[++i];
    else if (a === "--mapping") args.mapping = argv[++i];
    else if (a === "--emit-mapping") args.emitMapping = argv[++i];
    else if (a === "--write") args.write = true;
    else if (a === "--verify") args.verify = argv[++i];
    else return usage();
  }
  if (!args.root) return usage();
  if (args.verify !== null && args.verify.startsWith("-")) return usage();
  const modeCount = [args.write, args.verify !== null].filter(Boolean).length;
  if (modeCount > 1) return usage();
  if (args.emitMapping && (args.mapping || args.write || args.verify !== null)) return usage();

  let rootDir = resolve(process.cwd(), args.root);
  try { rootDir = realpathSync(rootDir); } catch {}
  const seed = loadSeed(REPO_ROOT);

  if (args.verify !== null) return runVerify(rootDir, args, seed);

  const ledgerPath = resolve(rootDir, "REQUIREMENTS.md");
  let buf;
  try { buf = readFileSync(ledgerPath); } catch (e) { console.error(`${ledgerPath}: ${e.message}`); return 1; }
  const text = buf.toString("utf8");
  const parsed = parseLedger(text);
  const readProblem = ledgerReadProblem(text, parsed);
  if (readProblem) { console.error(readProblem); return 1; }
  const base = baseRefusals(buf, text, parsed);
  if (base.length) { for (const p of capProblems(base)) console.error(p); return 1; }

  let mapping, fromDefault = false, mappingPath = null;
  if (args.mapping) {
    mappingPath = resolve(rootDir, args.mapping);
    const realRoot = realpathSync(rootDir);
    const realMap = (() => { try { return realpathSync(mappingPath); } catch { return resolve(mappingPath); } })();
    if (!realMap.startsWith(realRoot + sep) && realMap !== realRoot) { console.error(`${mappingPath}: lies outside --root`); return 1; }
    mappingPath = realMap;
    const read = readMapping(mappingPath, rootDir, text);
    if (read.problems.length) { for (const p of capProblems(read.problems)) console.error(p); return 1; }
    mapping = read.mapping;
    const vprobs = validateMapping(mapping, text, seed);
    if (vprobs.length) { for (const p of capProblems(vprobs)) console.error(p); return 1; }
  } else {
    const ct = checkTree(text);
    if (ct.problems.length === 0) {
      mapping = buildIdentityMapping(text);
    } else if (isFlatLedger(text)) {
      const built = buildDefaultMapping(text, seed);
      if (built.problems.length) { for (const p of capProblems(built.problems)) console.error(p); return 1; }
      mapping = built.mapping; fromDefault = true;
    } else {
      // R-1167, T23: name the tree (or near-tree) heading(s) found, not just the tree
      // checker's generic first problem — a hand-built partial tree (real CAP/FEAT/SUB
      // headings) and a near-miss heading both need --mapping, for different reasons.
      const treeHeadingCount = ct.parsed.headings.length;
      const detail = treeHeadingCount > 0
        ? `this ledger already holds ${treeHeadingCount} capability, feature or subgroup heading(s) and is not a passing tree (${ct.problems[0] ?? "see the tree checker"})`
        : (ct.problems[0] ?? "see the tree checker");
      console.error(`${ledgerPath}: this ledger is neither flat nor a passing tree; supply --mapping (${detail})`);
      return 1;
    }
  }

  if (args.emitMapping) {
    const dest = resolve(rootDir, args.emitMapping);
    if (existsSync(dest)) { console.error(`${dest}: already exists`); return 1; }
    mkdirSync(dirname(dest), { recursive: true });
    writeFileSync(dest, `${JSON.stringify(mapping, null, 2)}\n`);
    console.log(`wrote ${dest}`);
    return 0;
  }

  const output = applyMapping(text, mapping, seed);
  const proof = proveLift(text, mapping, output, seed.text, { fromDefault });
  {
    // R-1162: each plan line carries the heading's OWN subtree row count (its rows plus every
    // descendant's), as the written ledger will hold them, not just its own leaf rows.
    const planNodes = flattenNodes(mapping);
    const ownRows = new Map(planNodes.map((n) => [n.id, expandRowIds((n.node.rows ?? []).join(",")).length]));
    const children = new Map();
    for (const n of planNodes) if (n.parent) { if (!children.has(n.parent)) children.set(n.parent, []); children.get(n.parent).push(n.id); }
    const subtreeCount = (id) => (ownRows.get(id) ?? 0) + (children.get(id) ?? []).reduce((s, c) => s + subtreeCount(c), 0);
    for (const n of planNodes) console.log(`${n.id}: ${subtreeCount(n.id)} row(s)`);
  }
  for (const [oldHeading, newId] of detectMoves(text, mapping)) console.log(`${oldHeading} -> ${newId}`);
  if (proof.problems.length) { for (const p of capProblems(proof.problems)) console.error(p); return 1; }
  console.log(proof.summary);

  if (!args.write) return 0;

  const repoRoot = repoRootFor(rootDir);
  if (!repoRoot) { console.error(`${rootDir}: git is not on PATH, or this is not a git repository`); return 1; }
  const relLedger = relative(repoRoot, ledgerPath).split(sep).join("/");
  const clean = gitClean(repoRoot, relLedger);
  if (!clean.ok) { console.error(`--write refused: ${clean.reason}`); return 1; }
  if (mappingPath) {
    const relMap = relative(repoRoot, mappingPath).split(sep).join("/");
    const mapClean = gitClean(repoRoot, relMap);
    if (!mapClean.ok) { console.error(`--write refused: mapping ${mapClean.reason}`); return 1; }
  }
  const wtScan = worktreeScan(repoRoot, relLedger);
  if (!wtScan.ok) { console.error(`--write refused: ${wtScan.reason}`); return 1; }

  const reread = readFileSync(ledgerPath);
  if (!reread.equals(buf)) { console.error(`--write refused: ${ledgerPath} changed since the proof`); return 1; }
  const tmp = `${ledgerPath}.lift-${process.pid}.tmp`;
  try {
    writeFileSync(tmp, output);
    renameSync(tmp, ledgerPath);
  } catch (e) {
    try { rmSync(tmp, { force: true }); } catch {}
    console.error(`--write refused: could not replace the ledger (${e.message})`);
    return 1;
  }
  return 0;
}

function runVerify(rootDir, args, seed) {
  const repoRoot = repoRootFor(rootDir);
  if (!repoRoot) { console.error(`${rootDir}: git is not on PATH, or this is not a git repository`); return 1; }
  const relLedger = relative(repoRoot, resolve(rootDir, "REQUIREMENTS.md")).split(sep).join("/");
  const headClean = gitClean(repoRoot, relLedger);
  if (!headClean.ok) { console.error(`--verify refused: ${relLedger} ${headClean.reason}`); return 1; }
  let mapping = null;
  if (args.mapping) {
    const mappingPath = (() => { try { return realpathSync(resolve(rootDir, args.mapping)); } catch { return resolve(rootDir, args.mapping); } })();
    const relMap = relative(repoRoot, mappingPath).split(sep).join("/");
    const mapClean = gitClean(repoRoot, relMap);
    if (!mapClean.ok) { console.error(`--verify refused: ${relMap} ${mapClean.reason}`); return 1; }
    const blob = git(repoRoot, ["show", `HEAD:./${relMap}`]);
    if (blob.status !== 0) { console.error(`--verify refused: could not read HEAD:./${relMap}`); return 1; }
    let raw = blob.stdout;
    if (raw.startsWith(BOM)) raw = raw.slice(1);
    try { mapping = JSON.parse(raw); } catch (e) { console.error(`--verify refused: HEAD:./${relMap} is not valid JSON (${e.message})`); return 1; }
  }
  const input = git(repoRoot, ["show", `${args.verify}:./${relLedger}`]);
  if (input.status !== 0) { console.error(`--verify refused: could not read ${args.verify}:./${relLedger}`); return 1; }
  const expected = git(repoRoot, ["show", `HEAD:./${relLedger}`]);
  if (expected.status !== 0) { console.error(`--verify refused: could not read HEAD:./${relLedger}`); return 1; }
  const inputText = input.stdout;
  if (!mapping) {
    const ct = checkTree(inputText);
    mapping = ct.problems.length === 0 ? buildIdentityMapping(inputText) : buildDefaultMapping(inputText, seed).mapping;
  }
  if (!mapping) { console.error(`--verify refused: ${args.verify}:./${relLedger} cannot be lifted by the default`); return 1; }
  const output = applyMapping(inputText, mapping, seed);
  if (output === expected.stdout) { console.log(`--verify ${args.verify}: matches HEAD`); return 0; }
  const a = output.split("\n"), b = expected.stdout.split("\n");
  const i = a.findIndex((line, n) => line !== b[n]);
  console.error(`--verify refused: line ${i + 1} differs from HEAD`);
  return 1;
}
```
