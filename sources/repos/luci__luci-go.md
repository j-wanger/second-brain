---
repo: luci__luci-go
url: https://github.com/luci/luci-go
commit: 8764bfd355389d2b9da11acea37f52ae8b9f5dfe
studied: 2026-11-16
files_read: [README.md, GEMINI.md, analysis/README.md, analysis/internal/changepoints/sorbet/client.go, analysis/internal/changepoints/sorbet/query.go]
---
Go source for Chromium's LUCI continuous-integration services (this checkout holds only the `analysis` service, which tracks test failures); in scope are its agent-context file and an LLM-based culprit-finding feature for test regressions.

## Items

### 1. technique: Bound the LLM's candidate set statistically before prompting: suspect commits come from the changepoint's 99% confidence interval, narrowed to the nominal range and then to the 50 commits before the failure if more than 50 suspects remain.
file: `analysis/internal/changepoints/sorbet/query.go`
> 	// The maximum number of CL suspects to analyse.
> 	MaxSuspectCLs = 50
file: `analysis/internal/changepoints/sorbet/query.go`
> 	if int(endPos-startPos+1) <= maxSuspects {
> 		// 99% confidence range is satisfactory.
file: `analysis/internal/changepoints/sorbet/query.go`
> 	// There are too many suspects.
> 	// Focus on the nominal range only (accurate for deterministic regressions only).
> 	startPos = c.NominalEndPreviousSegment + 1
> 	endPos = c.NominalStartNextSegment
> 
> 	if int(endPos-startPos+1) > maxSuspects {
> 		// Still too large. Look at the 50 prior to the start of the
> 		// new behaviour.
> 		startPos = endPos - 50

### 2. technique: Culprit-analysis prompt assembly: failure reason, line-numbered test file, each suspect commit's message with touched files capped at 100 per commit, then a forced per-commit analysis followed by a prioritized conclusions section.
file: `analysis/internal/changepoints/sorbet/query.go`
> 		for i, file := range cl.Commit.TreeDiff {
> 			if i > 100 {
> 				prompt.WriteString(fmt.Sprintf("(%v other files changed, details omitted for brevity)", len(cl.Commit.TreeDiff)-100))
file: `analysis/internal/changepoints/sorbet/query.go`
> 	prompt.WriteString("Go through each commit in order, and write out:\n")
> 	prompt.WriteString("- a description of the change\n")
> 	prompt.WriteString("- factors that may rule the change in and/or out from causing the test failure\n")
> 	prompt.WriteString("- your assessment of whether the change made the test failure appear\n")
> 	prompt.WriteString("\n")
> 	prompt.WriteString("Then, under a section heading for conclusions, identify the most likely commit(s).\n")
file: `analysis/internal/changepoints/sorbet/query.go`
> 		result.WriteString(fmt.Sprintf("line %v: %s\n", i+1, line))

### 3. technique: Return the exact prompt alongside the model response, and treat context fetches (test source code) as best effort that never blocks the analysis.
file: `analysis/internal/changepoints/sorbet/query.go`
> 	response := AnalysisResponse{
> 		Response: result.Candidate,
> 		Prompt:   prompt,
> 	}
file: `analysis/internal/changepoints/sorbet/query.go`
> 		// Downloading code is best effort only, it should not block analysis.

### 4. instance: Repo-level agent context file (GEMINI.md) that points to a nested one for a subtree and tells the model to build and test only the directory it changes, since whole-repo runs are slow. (unmeasured)
file: `GEMINI.md`
> The frontend code lives in `milo/ui/`; see `milo/ui/GEMINI.md` for details
> navigating this part of the repo.
file: `GEMINI.md`
> As builds of the entire repository can take some time, it is best to only
> build the directory you need, e.g. if working on ResultDB:
file: `GEMINI.md`
> Running all tests in `go.chromium.org/luci/...` takes a long time, so it is best
> to run only the directory you need.
