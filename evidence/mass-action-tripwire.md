---
name: Stop a run that would act on an implausible scale
aliases: [tripwire, short read is an error]
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
  - {to: guard-fails-closed, as: technique}
---
A run that would open 100 or more issues waits 30 minutes, then crashes. Added after an outside service returned a short list with no error: a short or empty read is an error, not nothing to do.

## Sources
- notes/items/go-dev-wiki-watchflakes.md: Go's watchflakes tripwire, added after Go issue 72731

## History
- 2026-11-16 b8: created from Go's watchflakes
- 2026-11-16 b8: attached to guard-fails-closed (created from the ggshield pre-push reference)
