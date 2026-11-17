---
name: Delete the reward files when the grader itself fails
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a model grader fails for an infrastructure reason, such as a rate limit or API error, remove every reward file so the trial errors instead of a partial score; a low score from a judge that ran still counts.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: tasks/mastodon-clone/tests/cua_blend.sh HARD-FAIL rule (unmeasured)

## History
- 2026-11-17 b110: created from the swe-marathon repo study
