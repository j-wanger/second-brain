---
name: Disable ambient context and pass each arm's elements explicitly
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Launch each variant with all ambient skills disabled and only that variant's skills passed by path, so no user or project skill enters any arm and the evaluated context is exact.

## Sources
- notes/items/gh-agentskills-agentskills.md: pi's no-skills flag plus repeatable skill paths; the note says a probe is needed to confirm skill folders from ancestor directories are also dropped

## History
- 2026-11-16 b10: created from the Agent Skills spec
