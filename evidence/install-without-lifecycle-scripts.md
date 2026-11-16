---
name: Install dependencies with lifecycle scripts off and a pinned lockfile
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Wherever an agent harness installs packages, disable install-time scripts (npm install --ignore-scripts or npm ci --ignore-scripts) and pin a lockfile so a new version cannot appear between runs.

## Sources
- notes/items/blog-gitguardian-com-the-nx-s1ngularity-attack-inside-the-credential-leak.md: proposed by the note author; the attack's payload ran as a postinstall script
- notes/items/gh-trailofbits-claude-code-devcontainer.md: NPM_CONFIG_IGNORE_SCRIPTS=true with SAVE_EXACT and MIN_RELEASE_AGE=1 set in the agent container's environment

## History
- 2026-11-16 b10: created from the Nx s1ngularity incident analysis
- 2026-11-16 b24: gained a Sources line from Trail of Bits' devcontainer
