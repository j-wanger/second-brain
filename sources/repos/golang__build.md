---
repo: golang__build
url: https://github.com/golang/build
commit: c89ba67b77d40935c21f63e1eedfc07d6240a3ab
studied: 2026-11-16
files_read: [README.md, cmd/watchflakes/README.md, cmd/watchflakes/main.go, cmd/watchflakes/close.go, cmd/watchflakes/internal/script/script.go]
---
Go's build-system tooling (this checkout holds only cmd/watchflakes): an automated bot that files test-flake failures from CI dashboards into GitHub issues, matches new failures to issues by per-issue rule scripts, and closes issues once statistics say the flake has stopped.

## Items

### 1. technique: Declare a flaky failure fixed only when silence is statistically unlikely under the old rate: p=(span/(span+silence))^(n-1) below closeAlpha 0.01, silence longer than the longest past gap, and at least 20 builds since.
file: `cmd/watchflakes/close.go`
> 	return math.Pow(float64(span)/float64(span+silence), float64(n-1))
file: `cmd/watchflakes/close.go`
> 	closeAlpha = 0.01
file: `cmd/watchflakes/close.go`
> 	// on the builders that produced this issue's flakes, before silence
> 	// counts as evidence. Without it, an issue goes quiet when the tree is
> 	// frozen or the fleet is down, neither of which says anything about
> 	// whether the flake was fixed.
> 	closeMinBuilds = 20
file: `cmd/watchflakes/close.go`
> 		// slowly: absorbing a quiet season into the span raises the
> 		// threshold, but it converges to season*ln(1/alpha)/burst, which
> 		// stays inside the season once a burst is more than ln(1/alpha)
> 		// flakes, so the issue would be closed and reopened forever. So also
> 		// require silence longer than any gap this issue has survived, which

### 2. idea: Absence of failures is evidence of a fix only in proportion to exposure; count runs since the last failure, not elapsed time, and collapse failures sharing one cause so the rate is not overstated.
file: `cmd/watchflakes/close.go`
> // Flakes sharing a commit are counted once. A single bad commit can fail on
> // many builders at once, and counting each one separately would overstate the
> // flake rate and so close the issue too eagerly.

### 3. technique: An automated bot acts only on artifacts it created and still owns, detected by a marker sentence it writes into the issue body; a human rewriting past the marker takes ownership away.
file: `cmd/watchflakes/close.go`
> // autoIssueMarker is the sentence postNew puts in the body of every issue
> // watchflakes files. Its absence means a human has rewritten the issue into
> // something that is no longer ours to close.
> const autoIssueMarker = "Issue created automatically to collect these failures."

### 4. technique: Circuit breaker on a bot's write volume: if a run would create 100 or more new issues (a sign of an incomplete upstream read), it sleeps 30 minutes and then crashes instead of posting.
file: `cmd/watchflakes/main.go`
> 		const tooManyNewIssues = 100
file: `cmd/watchflakes/main.go`
> 			log.Println("Backing off and then crashing out of abundance of caution:", err)
> 			time.Sleep(30 * time.Minute)
> 			log.Fatalln("Now crashing out of abundance of caution:", err)

### 5. finding: Of the issues the bot filed, 1194 carried its body marker but only 192 carried its Automation label, so ownership was keyed on the marker; a milestone check would have held back 350 issues.
file: `cmd/watchflakes/close.go`
> 	// 2026-08-27 a milestone check held back 350 issues, of which the great
file: `cmd/watchflakes/close.go`
> 	// missing from most of the issues watchflakes filed: as of 2026-08-27
> 	// the Test Flakes project held 1194 issues carrying the marker and only
> 	// 192 carrying the label. Requiring the label would leave the great
limits: single snapshot as of 2026-08-27 of one project (Test Flakes); no trials

### 6. technique: Each tracking issue carries its own classification script of "action <- pattern" rules; a failure record goes to the first matching rule's action (skip, post, default), and an unmatched failure files a new issue.
file: `cmd/watchflakes/internal/script/script.go`
> // A script is a sequence of rules of the form “action <- pattern”,
> // meaning send results matching pattern to the named action.
