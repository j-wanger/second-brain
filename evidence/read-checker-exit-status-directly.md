---
name: Read a checker's exit status directly, never through a pipe
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A wrapper calls the checker in process, or spawns it and reads its exit status directly; it never pipes the checker through another command that can mask the code.

## Sources
- notes/items/gh-betterleaks-betterleaks-issues-347.md: the note's rule, after issue 383 where a wrapper such as tee without pipefail was suspected of masking an exit code
- notes/items/gh-betterleaks-betterleaks-issues-383.md: hook shape: exec the scanner with no pipe, no || true and no set +e, so git reads the scanner's own exit status
- sources/repos/benchflow-ai__skillsbench.md: test.sh.template: after a pipe to tee the status is always 0, making every reward 1.0 (unmeasured)

## History
- 2026-11-16 b44: created from betterleaks issue 347 and PR 345; the wrapper cannot turn a failed check into a pass
- 2026-11-16 b44: Sources line added from betterleaks issue 383
- 2026-11-17 b116: Sources line from the SkillsBench repo note; statement unchanged
