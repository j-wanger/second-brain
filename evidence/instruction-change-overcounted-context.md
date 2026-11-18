---
name: Changed instructions were counted twice in the context estimate
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
Replaying 25 saved coding-agent sessions, each hourly instruction change overcounted the context estimate by 12,788 tokens (10 of 25 sessions), firing compaction and warnings about 6% of a 200K window early; unaffected sessions estimated a median 300 tokens under.

## Sources
- sources/repos/pydantic__pydantic-ai.md: TOKEN_COUNTING_AUDIT.md; one local session database, one model with a 1M window and default plugins

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
- 2026-11-18 f-b150: verifier b150 (log 20024): 'others were within 300' replaced; the source gives 300 as the median shortfall, not a bound on every other session
