---
repo: Kesin11__actions-timeline
url: https://github.com/Kesin11/actions-timeline
commit: 954810a2366f6aa60d4b2c597e83f802715531fb
studied: 2026-11-16
files_read: [README.md, .github/copilot-instructions.md, .claude/skills/verify-composite-expansion/SKILL.md, .claude/skills/verify-composite-expansion/scripts/verify_composite.sh, .github/workflows/copilot-setup-steps.yml]
---
A GitHub Action (and Deno CLI) that renders a workflow run's jobs and steps as a Mermaid gantt chart in the run summary. Its only agent angle is a small project skill and a shared agent-instructions file.

## Items

### 1. instance: a project skill verifies a feature by bundling one data-collection script and a checklist comparing tool output against ground-truth logs (unmeasured)
file: `.claude/skills/verify-composite-expansion/SKILL.md`
> Verify the correctness of composite action expansion by comparing CLI output with actual GitHub Actions logs.
file: `.claude/skills/verify-composite-expansion/SKILL.md`
> Use `scripts/verify_composite.sh` to collect all data at once.
file: `.claude/skills/verify-composite-expansion/SKILL.md`
> - **Time consistency**: Child row start/end times should fit within the parent composite duration, and the next top-level step should start after the parent completes
> - **Log consistency**: Child row ordering and names should be traceable to the grouped job log blocks
