---
name: Replay a labelling rule over history before it acts
aliases: [query mode, dry run on past data]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run a new labelling rule over past records without posting or acting, and explain each label it would change, before trusting it on live data.

## Sources
- notes/items/go-dev-wiki-watchflakes.md: watchflakes query mode runs one pattern over history without posting; proposed for replaying a rerun rule over past red runs
- notes/items/gh-primefoldtools-andon.md: a pipe guard and a claim grammar replayed over recorded Bash calls before shipping; promotion proposed on a numeric bar

## History
- 2026-11-16 b8: created from Go's watchflakes
- 2026-11-16 b38: Sources line from Andon
