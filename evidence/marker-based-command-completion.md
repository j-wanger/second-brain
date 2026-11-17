---
name: Detect a command's end by a marker it echoes, not a fixed wait
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Detect that a terminal command finished by echoing a unique marker after it and polling the pane for that marker, then strip the marker from the output, rather than waiting a fixed time.

## Sources
- notes/items/gh-stanford-iris-lab-meta-harness-tbench2-artifact.md: inherited from Terminus-KIRA; 600 s block timeout
- notes/items/gh-swe-agent-swe-rex.md: SWE-ReX waits for a fixed PS1 marker and echoes the exit code between sentinel strings, after a bash -n syntax check; the authors call the bashlex layer very buggy

## History
- 2026-11-16 b60: created from the Meta-Harness Terminal-Bench 2 artifact study
- 2026-11-17 b69: attached SWE-ReX
