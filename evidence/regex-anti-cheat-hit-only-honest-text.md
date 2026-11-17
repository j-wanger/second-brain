---
name: A regex anti-cheat scan of agent code hit only honest text
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
  - {to: checks-judged-by-action, as: evidence+}
---
In one logged benchmark run, a regex scan of the agent's code for cheating matched only legitimate documentation URLs and project-name mentions, never a cheat attempt; it was replaced by capability-level defenses such as pinned hashes and binary scans.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: tasks/mastodon-clone/tests/anti_cheat.py header; one task, one experiment log, no hit counts given; the authors call it net negative

## History
- 2026-11-17 b110: created from the swe-marathon repo study
