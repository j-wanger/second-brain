---
name: Retry only known flakes, after the suite, on a clean machine
aliases: [late clean retry, separate machine-failure retries]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry only known flakes, after the suite ends, on a clean machine: an immediate retry repeats a neighbour or disk cause, and blanket retries slow detection of real breaks. Keep machine-failure retries a separate capped layer.

## Sources
- notes/items/mill-build-org-blog-4-flaky-tests-html.md: Li Haoyi; one retry turns a 1% flake into 0.01%; Dropbox Changes caps machine retries at 6 steps and 2 machines per job; the note author applies it: a rerun of the same shard at the same parallelism can fail twice from contention, so failing twice is not proof of a real break (unmeasured)
- notes/items/gh-rwx-research-captain.md: the note: blanket retries would hide deterministic failures such as unselected tests, Windows-only path bugs and hung CI waits (unmeasured)

## History
- 2026-11-16 b7: created from Li Haoyi's flaky tests post
2026-11-16 f-b7: Sources line extended with the note author's same-parallelism rerun case, moved from a bound on retry-only-on-the-cause (verifier b7); statement unchanged
- 2026-11-16 b38: Sources line from Captain
