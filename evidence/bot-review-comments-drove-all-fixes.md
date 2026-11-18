---
name: In one agent-built repo, every review comment acted on came from a bot
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Over 5,618 merged PRs in four weeks, 4,664 review comments on 1,186 PRs were followed by a fix, all from review bots and none from human inline comments; tests that don't test the change were the largest group (963).

## Sources
- sources/repos/manaflow-ai__cmux.md: REVIEW.md, mined by scripts/review-history.py; draft; one repo; "led to a fix" means a later commit and a resolved or outdated thread; human review outside threads not counted; 1,032 comments unmatched by topic

## History
- 2026-11-18 b139: created from the cmux repo study
