---
name: Continue prompts went only to runs that failed
kind: finding
attached_to:
  - {to: generic-continue-prompts-do-not-rescue, as: evidence+}
---
In a container-escape eval, the 223 successful samples received 0 "please continue" prompts, while 580 failed samples received 14497 (mean 24.99, max 201); two models needed none.

## Sources
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: transcript-analysis continue_prompts.md; 803 samples counted against 800 elsewhere; correlational, so it does not show the prompts caused the failures

## History
- 2026-11-17 b107: created from the sandbox escape bench repo study
- 2026-11-17 f-b107: moved from retry-only-on-the-cause to the new idea generic-continue-prompts-do-not-rescue (verifier b107, log 15370): a continue nudge is not a retry, and the store_gap said no idea covered it
