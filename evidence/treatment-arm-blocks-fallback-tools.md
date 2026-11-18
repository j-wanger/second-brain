---
name: Block the built-in tools in a tool arm so it cannot fall back to baseline
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
In an A/B of an added tool, the treatment arm blocks the built-in search, shell, glob and read tools by default, so the agent cannot skip the new tool and tie the baseline; looser modes carry a validity warning.

## Sources
- sources/repos/sjarmak__codeprobe.md: src/codeprobe/core/mcp_policy.py strict, pragmatic and loose modes (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
