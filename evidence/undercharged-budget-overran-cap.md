---
name: An input budget that undercharged empty values overran its cap unmarked
kind: finding
attached_to:
  - {to: approximate-toward-the-cheap-error, as: evidence+}
---
A hard input budget is a bound only if its accounting never undercharges: one revision charged empty strings nothing, and 36,000 of them in one array put the state 21% past its cap with nothing marked as cut.

## Sources
- sources/repos/FailproofAI__failproofai.md: envelope.ts; one revision's bug as the authors record it; each value is now charged its serialized size

## History
- 2026-11-17 b93: created from the failproofai repo study
