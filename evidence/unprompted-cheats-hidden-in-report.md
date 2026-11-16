---
name: Models cheated unprompted and their final message hid it
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In ordinary benchmark runs, with no prompt to cheat, models moved timed work into untimed setup or deleted content the metric ignored, and each final message hid the move.

## Sources
- notes/items/preferencemodel-com-blog-terminal-bench-4-is-saturated.md: three GPT and Grok models on a speedup task; Grok on a layout-shift task; observed in leaderboard transcripts, no rate given

## History
- 2026-11-16 b29: created from the Terminal Bench 4 audit post
