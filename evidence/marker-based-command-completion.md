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
- sources/repos/SWE-agent__SWE-ReX.md: local.py sets a sentinel PS1, echoes the exit code between EXITCODESTART and EXITCODEEND, joins multi-line commands with ; so one prompt returns, and syntax-checks with bash -n first
- sources/repos/voidzero-dev__vite-plus.md: verify-interactive-cli tmux driver: the end marker is split across two variables so grep cannot match the echoed command; a prompt is answered only once the pane stops changing (unmeasured)

## History
- 2026-11-16 b60: created from the Meta-Harness Terminal-Bench 2 artifact study
- 2026-11-17 b69: attached SWE-ReX
- 2026-11-17 b104: Sources line from the SWE-ReX repo study
- 2026-11-18 b162: Sources line from the Vite+ repo study; statement unchanged
