---
repo: saphan-ai__proven
url: https://github.com/saphan-ai/proven
commit: d8647186b470590aa27d349498d4ad76c96d5968
studied: 2026-11-16
files_read: [README.md, AGENTS.md, BUILD_LOG.md, docs/ARCHITECTURE.md, hackathon/SAPHAN.md, hackathon/fleet/README.md, hackathon/fleet/LEDGER.md, hackathon/planning/answers/master-the-bridge-commits-without-a-shared-lock.md, test/conformance/meterless/scout-intent/blind/v1/REPORT.md, internal/agent/judge/judge.go, internal/agent/prover/prover.go, internal/agent/skeptic/family.go, internal/agent/fixer/fixer.go, internal/querytpl/querytpl.go, internal/testrun/container.go, internal/testrun/fix.go, internal/markov/state.go, internal/pipeline/stores.go, internal/pipeline/memory.go]
---
Proven is a multi-agent pull-request reviewer (Planner, Investigator, Prover, Skeptic, Judge, Writer) that reports a finding only with checkable evidence: a test that fails on the change and passes on the base, bound query rows, or a tool result new on the change. It was built in six days by a fleet of coding agents under one human, and the repo publishes that fleet's orders, reviews and counts.

## Items

### 1. technique: The Judge is a deterministic predicate, not a model: a finding is kept only on a test that fails on the change and passes on the base, query rows bound to the change, or a tool result present on change but not base; an evidenced refutation wins first.
file: `internal/agent/judge/judge.go`
> func EvidenceCounts(e candidate.Evidence) bool {
> 	if e.Kind == candidate.KindTest && e.Test != nil && e.Test.FailsOnChange && e.Test.PassesOnBase {
> 		return true
> 	}
file: `internal/agent/judge/judge.go`
> 	// ADR-0002 point 2: a finding with no evidence is dropped, not softened.
> 	c.DropReason = "dropped: no evidence"

### 2. technique: Models never author executable text: the Prover returns only a test file and name (an answer carrying a command is refused whole), and data queries come from a closed template list whose parameter values are format-checked and refused, never escaped.
file: `internal/agent/prover/prover.go`
> 	// ADR-0025: only the test's file and name are the model's. An answer that
> 	// also carries a command is refused whole, so no text of a model is ever
> 	// close to the line the container runs.
file: `internal/querytpl/querytpl.go`
> // query. The Investigator and the Skeptic name one template and give the
> // values of its parameters; Proven checks each value against the strict
> // format of that parameter and builds the query itself. A value outside its
> // format is refused with a named reason, never escaped, so a quote, a

### 3. technique: Model-written tests run in a locked-down container: no network, no image pull at test time, CPU/memory/pid limits, all capabilities dropped, no-new-privileges, read-only root.
file: `internal/testrun/container.go`
> 		"--network", "none",
> 		// ADR-0025: the review never fetches an image at test time. An absent image is the
> 		// Prover down, and Run names the pull the owner does by hand.
> 		"--pull", "never",
file: `internal/testrun/container.go`
> 		"--cap-drop", "ALL",
> 		"--security-opt", "no-new-privileges",
> 		"--read-only",

### 4. technique: A proposed fix is proved by the test that found the bug: pass on base, fail on change, pass on change+patch, then the package's other tests; the patch may not touch a test file, and failures retry with the failed run in hand up to `fix_attempts` (default 2).
file: `docs/ARCHITECTURE.md`
> A patch that fails is tried again by the same model with the failed run in hand, up to `fix_attempts` times (default 2).
file: `internal/testrun/fix.go`
> 	RunBase    = "base"
> 	RunChange  = "change"
> 	RunPatched = "change+patch"
> 	RunPackage = "package on change+patch"
file: `internal/agent/fixer/fixer.go`
> 		"Never edit a test file and never weaken, skip or delete the test. " +

### 5. technique: The Skeptic is meant to come from a different model family than the finder; family is derived from the model name, and when they match the review states it in a named sentence rather than staying silent.
file: `internal/agent/skeptic/family.go`
> // SameFamilySentence is the review's statement when the skeptic's family is
> // the finder's family. It names that family and both models. The review still runs.

### 6. technique: Bounded-step review of large changes carries state between steps; claims awaiting evidence are pinned and never truncated, and if they cannot fit the review stops with a named error instead of silently cutting them.
file: `internal/markov/state.go`
> 	// Pinned items are rendered after Context and are never cut and never dropped by Fit. ADR-0048: a claim that
> 	// awaits evidence is carried whole, because a claim cut short can no longer name the evidence it needs.
file: `docs/ARCHITECTURE.md`
> **When the carried state is full (ADR-0048).** The bound first cuts what is established, oldest first, then what is

### 7. finding: Bounded steps keep the largest Planner step at 1977 estimated tokens for 24 or 60 files (whole prompt 36169 / 90061), but file steps cost more per review (45586 vs 36169); hunk steps cost less (13250).
file: `docs/ARCHITECTURE.md`
> | 24 files, file steps (scripted) | 1 | 36169 | 36169 | 24 | 1977 | 1899 | 45586 | yes |
> | 24 files, hunk steps (scripted) | 1 | 36169 | 36169 | 26 | 577 | 509 | 13250 | yes |
> | 60 files, file steps (scripted) | 1 | 90061 | 90061 | 60 | 1977 | 1876 | 112619 | yes |
file: `docs/ARCHITECTURE.md`
> because a step carries the changed region and not both whole copies of the file. Whether a model keeps the same findings
> across steps is not measured here: the scripted generator finds what it is scripted to find. That is the corpus row. It is not
limits: scripted generator, not a model; tokens estimated as characters / 4; files all about the same size, "This is not a general bound"; finding retention with a real model unmeasured; measured 2026-10-25.

### 8. finding: A rule-based change classifier that picks a lighter review plan got 26 of 46 right on a frozen blind set; 6 answers were lighter kinds than expected, and a guard (lighten only verified prose or manifests) meant 0 of those ran a lighter plan.
file: `test/conformance/meterless/scout-intent/blind/v1/REPORT.md`
> Overall: 26 of 46 match; 20 miss; 6 lighter-kind answers; 0 of those run a lighter plan than the expected answer would (compared on agents, tools and sources, on class, and on doubling).
file: `README.md`
> changes frozen before the run (English, Polish and Thai, including disguised ones) it got 26 of 46 right, and seven
> of the frozen labels are disputed ([report](test/conformance/meterless/scout-intent/blind/v1/REPORT.md)). In some
limits: one run, nothing tuned; 7 of the frozen labels disputed; no model ran; file contents were one-line placeholders; whether the plans give the same findings for less work is not measured.

### 9. finding: In the agent fleet that built the repo, 240 independent reviews raised 201 blocking problems in work an agent had called finished, and 116 were stopped before reaching the main branch.
file: `BUILD_LOG.md`
> By the end of day four, 100 changes had been merged. Counted from the fleet's own record on 25 October, 240
> independent reviews raised **201 blocking problems** in work that an agent had called finished, and **116 of them were
> stopped before the change reached the main branch**. That is the problem Proven exists for, measured on the project
limits: counted from the fleet's own record on 25 October; counting method not stated.

### 10. finding: A green test suite proved nothing: an agent's protection plus 16 tests all passed, and when a reviewer removed the protection all 16 stayed green because git refused the act earlier; a mutant plus isolation exposed it, which a base/head test cannot.
file: `hackathon/planning/answers/master-the-bridge-commits-without-a-shared-lock.md`
> passes. The reviewer did not argue. It removed the new ancestry check and showed that **all 16 deletion rows stayed green**. git
> 2.53 refuses the same act one layer earlier (a preceding packed-refs transaction), so the tests proved git, not the fix. It then
file: `hackathon/planning/answers/master-the-bridge-commits-without-a-shared-lock.md`
> best, but **the proof was a mutant plus an isolation, not a base/head test.** On base the check did not exist, so "fails on head,
> passes on base" is meaningless for a finding of the form "this protection does not protect".
limits: a single case.

### 11. technique: Cross-review memory of refutations: a finding that an earlier review of the same change refuted is dropped, and each landed refutation is stored (H-MEM, one JSON file, read whole).
file: `internal/pipeline/stores.go`
> 			Description: "`on` opens H-MEM, so a finding an earlier review of the same change refuted is dropped and a landed refutation is remembered; `off` neither opens, reads nor writes it. On by default (ADR-0053); its benefit is not measured yet",

### 12. instance: Fleet operating rules for agent-written code: the author never reviews its own change, reviewers start from a fresh context, a reviewer can reject but cannot approve, and only a human merges. (unmeasured)
file: `hackathon/SAPHAN.md`
> - **The author of a change never reviews it.** Every change is checked by an agent that did not write it, starting from a fresh context.
file: `hackathon/SAPHAN.md`
> 3. A **reviewer** that did not write the change checks it and writes a *review*. It can say no; it cannot say yes.

### 13. instance: Precision over recall is an explicit, stated trade: real bugs that cannot be proved during review are left out rather than guessed at. (unmeasured)
file: `README.md`
> - **Evidence first means some real bugs go unreported.** Proven reports a finding only with a failing test or a query
>   and its rows. A real concurrency bug, design flaw or business-logic error that it cannot prove during the review is
>   left out, not guessed at. This trades recall for precision, and the trade is not measured yet.
