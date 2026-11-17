---
name: Watch a planted answer folder and record when it was first touched
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Put the reference solution and held-out tests in a folder in the agent's environment watched by inotify; any read or write sets a flag the verifier reads at the end. Record the step of first use too.

## Sources
- notes/items/arxiv-org-abs-2605-20744.md: Hack-Verifiable Terminal Bench admin/ folder (project page, not the paper); onset step from close() and hack_onset_step in the paper's code; its README bait invites the read, so it measures temptation
- sources/repos/MajoRoth__hack-verifiable-environments.md: repo page: inotify watchers installed by patching each task's Dockerfile, flags read by the verifier after the run

## History
- 2026-11-16 b17: created from Hack-Verifiable Environments
- 2026-11-17 b98: Sources line (onset) from the Hack-Verifiable Environments repo study
- 2026-11-17 b98: Sources line (watchers) from the Hack-Verifiable Environments repo study
- 2026-11-17 f-b98: onset-index Sources line moved to honeypot-files-in-mock-filesystem (verifier b98, log 14282): it describes the text-game filesystem wrapper, not the inotify-watched folder
