---
name: Read every isolation setting back in a probe
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Keep every isolation setting of a run, such as network off or read-only mounts, in a probe that reads the resulting state back, not only in the launch command that set it.

## Sources
- notes/items/gh-actions-runner-images-issues-14326.md: the note author's proposal after a setter reported success while changing nothing
- notes/items/gh-anthropics-sandbox-runtime.md: on Windows, start-up runs probe connects as the sandbox account and refuses to start if any gets out
- notes/items/gh-infini-ai-lab-hermit.md: named must-be-absent paths (task data, secrets); a relay inside the sandbox reports them missing before the command runs
- notes/items/gh-nvidia-openshell.md: checks and hashes its own fence per launch; by its own comment a binding, not proof of enforcement
- notes/items/gh-openai-codex.md: threat list as recorded per-run probes; proposed
- notes/items/gh-openhands-openhands.md: after launch, reads the port binding back and stops the container unless it is loopback
- notes/items/gh-scaleapi-swe-bench-pro-os.md: probe tasks print network reach, reflog, stash, hooks and hidden-test visibility
- notes/items/neurips-cc-virtual-2026-168270.md: audited verdicts never recorded the privilege grader separation needed
- notes/items/openai-com-index-building-codex-windows-sandbox.md: escape smoke tests through the sandbox
- notes/items/openai-com-index-securing-our-frontier-model-training-environment.md: per-run DNS probe; proposed

## History
- 2026-11-16 b11: created from runner-images issue 14326
- 2026-11-16 b20: Sources line from sandbox-runtime
- 2026-11-16 b21: Sources line from Hermit; statement unchanged
- 2026-11-16 b22: Sources line from OpenShell
- 2026-11-16 b22: Sources line from the Codex sandbox crates
- 2026-11-16 b22: Sources line from OpenHands; the OpenShell and Codex lines shortened for room
- 2026-11-16 b23: Sources line from SWE-bench Pro; statement unchanged
- 2026-11-16 b24: gained a Sources line from the fresh-flags audit
- 2026-11-16 b25: Sources line from the Codex Windows sandbox post
- 2026-11-16 b25: Sources line from OpenAI's training-environment post; Codex crates line shortened for room
