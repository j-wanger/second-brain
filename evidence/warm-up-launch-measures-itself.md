---
name: Warm each tool once before the timed step, and print the first-launch time
kind: technique
attached_to:
  - {to: time-bound-measures-the-platform, as: technique}
---
Before the real step, run each tool once with the same inputs so it finds its files cached. Print each first-launch time; if all are under about 1 s, delete the step. It moves the cost earlier, not away.

## Sources
- notes/items/gh-actions-runner-images-issues-14096.md: the maintainers' workaround; they say it moves the cost, it does not remove it
- notes/items/gh-actions-runner-images-issues-14096.md: the note's addition: the step prints first-launch times and is deleted if every one is under about 1 s
- notes/items/gh-actions-runner-images-issues-14096.md: the note's inference: warm the image before scored agent runs with a timeout, or the first variant run is biased

## History
- 2026-11-16 b44: created from runner-images issue 14096; keeps a cold first launch out of a timed step
