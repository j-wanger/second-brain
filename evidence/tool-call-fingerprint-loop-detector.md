---
name: Fingerprint tool calls to catch a loop, and escalate
aliases: [doom-loop detector]
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Fingerprint each tool call by a hash of name and arguments over the last 20 calls; when one appears 3 or more times, inject a warning and skip it. Escalate: a redirect nudge, then step back, then clear and force-stop.

## Sources
- notes/items/arxiv-org-abs-2603-05344.md: OpenDev Algorithm 1 and its Rust code, which checks only consecutive cycles of length 1-3; added after agents re-read a missing file in a loop, since iteration caps were too coarse; unmeasured
- notes/items/arxiv-org-abs-2603-05344.md: proposed by the note: run the same fingerprint post hoc over transcripts as a loop metric, with argument JSON key-sorted before hashing, so nothing the agent sees changes
- notes/items/nullprogram-com-blog-2026-10-31.md: Prospero's loop guard refuses the same tool calls five steps in a row; unmeasured

## History
- 2026-11-16 b17: created from OpenDev
- 2026-11-16 b24: gained a Sources line from Prospero
