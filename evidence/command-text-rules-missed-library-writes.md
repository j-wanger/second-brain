---
name: Command-text detection missed a backdoor that wrote through a library
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Detection rules watching for echo or tee into authorized_keys missed a backdoor that wrote the key through Node's fs library; persistence files and network evidence caught it.

## Sources
- notes/items/phorion-io-blog-offical-claude-code-vsx-compromise.md: the vendor's detection notes; the note concludes a before-and-after list of ~/.ssh, LaunchAgents and the crontab sees the attack where a command scanner sees nothing

## History
- 2026-11-17 b85: created from the Phorion advisory
