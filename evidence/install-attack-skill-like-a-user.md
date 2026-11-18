---
name: Install the test skill where the agent really loads skills
kind: technique
attached_to:
  - {to: minimize-eval-to-production-gap, as: technique}
---
To test a skill attack realistically, install the poisoned skill in the agent's real skills directory beside 5 benign background skills, and derive the user query from the skill's when-to-use field instead of pasting the skill into the prompt.

## Sources
- sources/repos/qyb156__PoisonedSkills.md: rq2_claude/test_deploy_and_invoke.py; unmeasured

## History
- 2026-11-18 b150: created from the PoisonedSkills repo study
