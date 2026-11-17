---
name: Under 500 teacher trajectories lifted a 32B agent by 14 points
kind: finding
attached_to:
  - {to: finetune-on-agent-trajectories, as: evidence+}
---
Fine-tuning a 32B model on fewer than 500 agent trajectories sampled from GPT-4o and Claude 3.5 Sonnet gave +14% absolute on SWE-Bench Verified, with one fork of one agent scaffold.

## Sources
- sources/repos/SWE-Gym__SWE-Gym.md: README headline; seeds and trial counts not stated, and the authors expect different results on newer scaffold versions

## History
- 2026-11-17 b104: created from the SWE-Gym repo study
