---
name: Detect a usage limit only in what the CLI itself said
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Classify a run as usage-limited by matching only the CLI's own output (its closing result, a refused rate-limit event, non-event stderr lines), never tool output in the transcript; on a hit, pause dispatch and re-queue the task.

## Sources
- sources/repos/common-pattern__claudeflow.md: internal/runner/usagelimit.go; rateLimitBackoff default 1h, since capacity is shared with the operator; unmeasured
- sources/repos/umputun__revmux.md: app/executor/codex.go matches failure patterns only on a non-zero exit and only against the output tail plus one stderr line, since findings text can contain rate-limit wording

## History
- 2026-11-17 b120: created from the claudeflow repo study
- 2026-11-18 b161: Sources line from the revmux repo note
