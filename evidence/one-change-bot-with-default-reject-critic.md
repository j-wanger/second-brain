---
name: One change per bot run, published only on a critic's approval
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
A repo bot runs deterministic upkeep every 30 minutes and an agent that may propose one change per daily run; a separate critique agent rejects when unsure, and the workflow publishes only on an approval marker with no rejection marker.

## Sources
- sources/repos/google-gemini__gemini-cli.md: tools/gemini-cli-bot README, brain/scheduled.md, critique SKILL.md and gemini-cli-bot-brain.yml; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
