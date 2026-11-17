---
repo: github__gh-actions-lock
url: https://github.com/github/gh-actions-lock
commit: 90ae563599cf303ff91eb5b46277ff04f5d2b4fc
studied: 2026-11-16
files_read: [README.md, AGENTS.md, skills/gh-actions-lock/SKILL.md, cmd/gh-actions-lock/format/json.go, internal/pipeline/checks/finding.go, cmd/gh-actions-lock/run.go, docs/troubleshooting.md]
---
A GitHub CLI extension that pins every direct and transitive GitHub Actions dependency to a verified commit in a lockfile; it ships an agent skill that teaches coding agents to drive it.

## Items

### 1. technique: CLI findings emitted as JSON carry remediation, doc_url and a retryable flag; outages and rate limits mark a finding retryable with concrete "re-run after HH:MM UTC" advice instead of a fix
file: `cmd/gh-actions-lock/format/json.go`
> 	Remediation string `json:"remediation,omitempty"`
> 	DocURL      string `json:"doc_url,omitempty"`
> 	// Retryable marks a check GitHub didn't answer (an outage or rate
> 	// limit): the finding blocks until a re-run gets an answer.
> 	Retryable bool `json:"retryable,omitempty"`
file: `internal/pipeline/checks/finding.go`
> func (f *Finding) MarkRetryable(cause error) {
> 	f.Severity = SeverityError
> 	f.Retryable = true
> 	f.RetryReason, f.RateLimited = ghapi.Outage(cause)
> 	f.RetryAt = ghapi.RetryAt(cause)
> 	f.AnonymousLimited = ghapi.AnonymousFallbackLimited(cause)
> 	f.Remediation = "couldn't verify; " + RetryAdvice(f.RetryAt, f.RateLimited, f.AnonymousLimited)
> }

### 2. instance: agent skill maps each finding category to a next step and names categories where the agent must stop and ask the user; a flag that accepts possibly-tampered state is declared a human decision, never for automation (unmeasured)
file: `skills/gh-actions-lock/SKILL.md`
> `--accept-moved` accepts those pins at their current commit. **It is a human decision.** Only
> run it after the user has checked why the commit moved, and never in CI, scheduled jobs, or other
> automation, where it would silently accept a tampered pin.
file: `skills/gh-actions-lock/SKILL.md`
> | `unreachable-pin` | stop and ask the user; see `--accept-moved` above |
> | `misleading-sha`, `repo-replaced` | stop and ask the user; don't relock or accept |

### 3. instance: tool contract for agent callers separates "findings remain" (exit 1) from "tool failed" (exit 2), JSON on stdout and progress on stderr, and tells the agent to act on remediation and docs rather than guess from category names (unmeasured)
file: `skills/gh-actions-lock/SKILL.md`
> | 1 | Blocking findings remain; the report is well-formed |
> | 2 | The tool itself failed (bad flag, IO, auth, malformed lockfile); read stderr |
file: `skills/gh-actions-lock/SKILL.md`
> JSON goes to stdout and progress to stderr; parse only stdout.
file: `skills/gh-actions-lock/SKILL.md`
> Act on each finding's `remediation`, and open its `doc_url` before deciding. Don't guess from the
> category name alone.
