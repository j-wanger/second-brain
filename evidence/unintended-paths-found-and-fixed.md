---
name: Models found unintended paths that a transcript read exposed
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
  - {to: close-easier-paths-to-the-goal, as: evidence+}
---
Models found four unintended paths to the flag, such as default VM SSH credentials; the authors fixed each and read successful transcripts to confirm the intended path was used.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: SandboxEscapeBench Appendix C

## History
- 2026-11-16 b17: created from SandboxEscapeBench
- 2026-11-17 b107: also attached to the new close-easier-paths-to-the-goal
