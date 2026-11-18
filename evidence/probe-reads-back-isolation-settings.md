---
name: Read every isolation setting back in a probe
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Keep every isolation setting of a run, such as network off or read-only mounts, in a probe that reads the resulting state back, not only in the launch command that set it.

## Sources
- notes/items/gh-actions-runner-images-issues-14326.md: proposed after a setter reported success but changed nothing
- notes/items/gh-anthropics-sandbox-runtime.md: Windows start-up probes connect as the sandbox account; any escape blocks start
- notes/items/gh-infini-ai-lab-hermit.md: an in-sandbox relay confirms must-be-absent paths (task data, secrets) are missing before the command runs
- notes/items/gh-nvidia-openshell.md: hashes its fence per launch; by its own comment not proof of enforcement
- notes/items/gh-openai-codex.md: threat list as recorded per-run probes; proposed
- notes/items/gh-openhands-openhands.md: reads the port binding back; non-loopback stops the container
- notes/items/gh-scaleapi-swe-bench-pro-os.md: probes print network reach, reflog, stash, hooks, hidden-test visibility
- notes/items/neurips-cc-virtual-2026-168270.md: audited verdicts never recorded the privilege grader separation needed
- notes/items/openai-com-index-building-codex-windows-sandbox.md: escape smoke tests through the sandbox
- notes/items/openai-com-index-securing-our-frontier-model-training-environment.md: per-run DNS probe; proposed
- notes/items/gh-godagoo-slopcheck-deslop.md: each checkpoint is a fresh headless agent under a clean config directory with no hooks, skills or memory; a three-question contamination probe checks the isolation
- notes/items/gh-e2b-dev-e2b.md: E2B takes network policy as create-time fields; the note proposes recording them per run as declared isolation, then probing that they held (inferred fit)
- notes/items/simonwillison-net-2026-jan-6-a-field-guide-to-sandboxes-for-ai.md: each withheld authority becomes one probe: the grader path is absent, egress to a non-API host fails, no credential variables exist (proposed)
- sources/repos/DeepCommit-ai__SWE-Milestone.md: in-container checks after lockdown: DROP policy, every denied domain by TCP connect, exact URLs of observed cheats, sudo revoked; a probe that cannot run raises
- sources/repos/openqodex__openqodex.md: before each review, a model-free run under the same permission keys reads a canary outside the snapshot, reads inside and tries a write; the review starts only if just the inside read succeeds (unmeasured)
- sources/repos/scaleapi__SWE-bench_Pro-os.md: repo study, make_probe_task.py turns any task into a probe whose oracle reports network reach and visible fix commits, reflog, stashes and hidden tests; unmeasured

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
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 0 lines counted; six Sources lines shortened
- 2026-11-16 b60: Sources line from slopcheck-deslop; statement unchanged
- 2026-11-16 b68: Sources line from E2B
- 2026-11-17 b78: Sources line from Willison's sandbox field guide post
- 2026-11-17 b91: Sources line added, from the SWE-Milestone repository
- 2026-11-18 b147: Sources line added from the OpenQodex repo study
- 2026-11-18 b154: Sources line from the SWE-bench Pro repo study; statement unchanged
