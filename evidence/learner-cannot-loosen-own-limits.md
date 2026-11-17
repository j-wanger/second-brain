---
name: The learner cannot edit the files that hold its own limits
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Keep a self-improving learner's metadata and limits in files it may not change: a spec check flags any changed or missing file there, repair restores it, and the rules are always read from the template root.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: hermit/spec.py flags changes under .hermit/; adapter-manifest.md reads structure and check from the template root, so an adapter cannot loosen its own constraints

## History
- 2026-11-17 b96: created from the Hermit repo's adapter spec
- 2026-11-17 f-b96: verifier b96 (log 14029): moved from limits-outside-the-agent (spend and stop limits) to independent-verifier: the limits are which files the learner may change and the template's checker, kept out of the learner's reach
