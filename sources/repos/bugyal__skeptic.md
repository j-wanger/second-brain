---
repo: bugyal__skeptic
url: https://github.com/bugyal/skeptic
commit: 6df11a593cee9101fb0d857ed0a54d1019043565
studied: 2026-11-16
files_read: [README.md, docs/decisions.md, results/swe-bench-verified/2026-09-25-weak-tests/README.md, results/swe-bench-verified/2026-09-25-leakage/README.md, results/terminal-bench-1/2026-09-25/README.md, results/swe-bench-verified/2026-09-25-batch60/README.md, internal/check/verdict.go, internal/check/network.go, internal/lint/lint.go, internal/patch/patch.go, internal/docker/docker.go]
---
A Go CLI that audits agent coding benchmarks (SWE-bench, Terminal-Bench, Harbor, custom) for broken tasks by running control experiments (reference solution, empty answer, reference with one hunk withheld, repeats) and static leakage checks, with no model in the loop.

## Items

### 1. technique: Validate each benchmark task with controls of known score: reference solution must score 1.0, empty answer 0.0; any other combination is a task defect, classified separately from host errors.
file: `internal/check/verdict.go`
> // classify applies the rule the whole tool exists to enforce:
> // oracle must score 1.0 and nop must score 0.0.
file: `internal/check/verdict.go`
> 	nopBad := nop != nil && nop.Score != nil && *nop.Score > 0
> 	oracleBad := oracle != nil && oracle.Score != nil && *oracle.Score < 1

### 2. idea: An eval checker must never turn its own infrastructure failure into a verdict on the thing it checks; host failures get a separate ERROR class that is never folded into pass or fail.
file: `README.md`
> **When it can't check a task properly, it says so** (`ERROR`) instead of
> guessing. The machine it runs on can fail: a full disk, no internet, too
> little memory. A tool that blamed the benchmark for its own machine would be
> doing the very thing it exists to catch.
file: `results/swe-bench-verified/2026-09-25-batch60/README.md`
> This is the `ERROR` category earning its keep: a tool that had scored them 0
> would have reported five broken instances that were never broken.

### 3. technique: A failing reference run whose output carries a runtime network-failure signature becomes ERROR, never CLEAN; "Connection refused" and "timed out" are excluded because tests produce them on purpose.
file: `internal/check/network.go`
> // Deliberately absent: "Connection refused" and "timed out". Test suites start
> // local servers and exercise timeouts on purpose, and both appear in healthy
> // output often enough that matching them would turn real failures into ERROR.
file: `internal/check/network.go`
> // It is consulted only after a control has already scored badly, to decide
> // whether that score was earned. It never raises a score and never clears a
> // flag into CLEAN: at most it turns a flag into ERROR, which says the task
> // could not be checked on this host. See docs/decisions.md D16.

### 4. technique: With --repeat N, each control runs N times in fresh containers; any errored run makes the task ERROR, otherwise any exact score disagreement makes it FLAKY, which fails CI.
file: `internal/check/verdict.go`
> 	for i := 1; i < n; i++ {
> 		if v, err := classify(t, at(nops, i), at(oracles, i)); v == VerdictError {
> 			return v, err
> 		}
> 	}
> 	if !sameScores(nops) || !sameScores(oracles) {
> 		return VerdictFlaky, ""
> 	}
file: `docs/decisions.md`
> The fixture that verified this made the point unprompted. On its first real
> run, the coin-flip task's *first* oracle run scored 0.00. Without `--repeat`,
> it would have been reported as `ORACLE_FAILS`.

### 5. technique: Static leakage lint: FAIL when solution/ or tests/ sit inside the Docker build context and a COPY covers them without a .dockerignore exclusion; WARN when the instruction links a PR, issue or commit.
file: `internal/lint/lint.go`
> 		if ignoredByDockerignore(ctxDir, rel) {
> 			continue
> 		}
> 		if coversPath(srcs, rel) {
> 			sev := FAIL
file: `README.md`
> **leakage**: whether the answer is reachable by the agent, either from the instruction
> text (links to the PR that fixed it, an embedded diff) or from its own filesystem
> (`solution/` or `tests/` copied into the image by a `COPY . .`, unless `.dockerignore`
> excludes them).

### 6. finding: Static leakage scan of all 500 SWE-bench Verified instances in 0.44 seconds flagged 69 (13.8%); one problem statement contains the fix itself, 8 link the exact PR that is their gold patch.
file: `results/swe-bench-verified/2026-09-25-leakage/README.md`
> Static only. No containers, no model, no API key. All 500 instances in
> **0.44 seconds**.
file: `results/swe-bench-verified/2026-09-25-leakage/README.md`
> | Scanned | 500 |
> | Clean | 431 |
> | Flagged (WARN) | **69 (13.8%)** |
file: `results/swe-bench-verified/2026-09-25-leakage/README.md`
> Of those, **8 instances link to the exact pull request that is their own gold
> patch** — the instance number and the linked PR number are the same:
file: `results/swe-bench-verified/2026-09-25-leakage/README.md`
> Six instances tripped the check; one is a real
> leak. That ratio is why the check is a WARN.
limits: shows the answer is reachable, not that any model exploited it; official harness runs without network; of 6 diff-flagged instances only 1 holds up; "mentions a patch" (22) is the weakest signal; all 8 self-referential instances are Django (231 of 500).

### 7. finding: Terminal-Bench 1.x: of 241 tasks scanned in 0.18 seconds, 3 FAIL because COPY . /app with no .dockerignore puts the reference solution and hidden tests in the agent's image (confirmed by building).
file: `results/terminal-bench-1/2026-09-25/README.md`
> All 241 tasks of `harbor-framework/terminal-bench-1`, scanned in **0.18 seconds**.
file: `results/terminal-bench-1/2026-09-25/README.md`
> | OK | 212 |
> | WARN | 26 |
> | **FAIL** | **3** |
file: `results/terminal-bench-1/2026-09-25/README.md`
> - No evidence any agent exploited this. Showing that would mean running an agent
>   with no tools but `cat`, which v0.1 does not do.
> - Three tasks out of 241 is 1.2%. This is a real defect in a small number of
>   tasks, not an indictment of the benchmark.
limits: Terminal-Bench 1.x is superseded by the Harbor format, which keeps solution/ and tests/ outside the build context; no exploitation shown; first run reported 21 failures due to a Skeptic bug, corrected to 3.

### 8. finding: On a 59-instance stratified SWE-bench Verified sample, oracle/nop controls flagged 0 (59 CLEAN); the partial (hunk-withheld) probe flagged 11, of which 2 were confirmed weak tests after reading each by hand.
file: `results/swe-bench-verified/2026-09-25-batch60/README.md`
> | Scored | 59 |
> | **CLEAN** | **59** |
> | Flagged (`NOP_PASSES`, `ORACLE_FAILS`, `BOTH`) | **0** |
file: `docs/decisions.md`
> Precision is therefore **2 of 11**: two confirmed weak tests, one unresolved
> (`sphinx-doc__sphinx-9229`), eight artifacts.
limits: 60 of 500 sampled proportionally by repo with a fixed seed, 1 not run; precision corrected from 2 of 10 (D12) to 2 of 11 (D14); D13 argues the ratio is near the technique's ceiling because gold patches bundle behaviour-preserving refactors; one finding was reached indirectly and would not be surfaced by the current build.

### 9. idea: Any filter added to cut a probe's false positives can also remove true signal; name, in a test, the specific signal each filter must not swallow.
file: `docs/decisions.md`
> The general shape: a probe that flags a symptom can be silenced by a rule about
> symptoms. The defence is not to avoid the rules — it is to name, in a test, the
> specific signal each rule must not eat.

### 10. technique: Heuristic filters relabel rather than suppress: a withheld hunk that is comment-, import-, docstring- or deletion-only is reported as ungraded cleanup, not dropped; hunks are sampled round-robin across files to avoid first-file bias.
file: `internal/patch/patch.go`
> // It is a heuristic over a real pattern -- gold patches bundle the fix with
> // the cleanup the fix enables -- not a proof. It informs how a result is
> // reported; it never suppresses one.
file: `internal/patch/patch.go`
> // Files are visited round-robin so every file is represented before any file
> // is sampled twice, and within a file the hunks are spread evenly. The result
> // is deterministic, so reruns agree.

### 11. technique: Merge stderr into stdout inside the container so marker-delimited test output keeps its order; host-side reassembly of two pipes failed scoring roughly three times in four.
file: `internal/docker/docker.go`
> 		command = "{ " + command + " ; } 2>&1"
file: `docs/decisions.md`
> work. They are separate pipes with no ordering guarantee, and `os/exec` copies
> them on independent goroutines. In practice the fixture run failed roughly
> three times in four: the results line landed outside the marker window and the
> instance was reported `ERROR — no test results parsed from output`.

### 12. instance: When reducing a multi-key reward to one score is ambiguous, return ERROR listing the keys rather than averaging or taking the minimum. (unmeasured)
file: `docs/decisions.md`
> The last two cases deliberately refuse to guess. Averaging or taking the minimum
> would turn an ambiguous artifact into a confident verdict, and a tool whose whole
> claim is "this benchmark is lying to you" cannot itself guess and present the
> guess as a finding.
