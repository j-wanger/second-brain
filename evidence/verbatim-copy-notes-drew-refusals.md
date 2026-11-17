---
name: Asking a model to copy transcript lines into notes drew refusals
kind: finding
attached_to:
  - {to: quote-bound-judgment, as: evidence-}
---
Asking one model to copy another model's transcript lines verbatim into segment notes drew refusals in 4 of 5 chunked trials; prose notes drew none, so quotes were then checked against the notes rather than the transcript.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: scripts/audit_common.py comment; v1.1 pilot, 5 chunked trials, one model (Claude Opus 5.5) at effort medium, high and max

## History
- 2026-11-17 b110: created from the swe-marathon repo study; a limit on how much verbatim copying a judge can be asked for, not on short cited quotes
