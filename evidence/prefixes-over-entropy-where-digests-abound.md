---
name: Prefer fixed credential prefixes to entropy rules where hex digests are common
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
For credentials, match a short list of fixed prefixes (private-key headers, AKIA, ghp_, github_pat_, provider key prefixes) rather than entropy or key-equals rules, which flag the hex digests that configs often hold.

## Sources
- notes/items/gh-thoughtworks-talisman.md: the noise level is inferred, not run; Talisman's own repo needs 16 ignore entries
- notes/items/phorion-io-blog-offical-claude-code-vsx-compromise.md: private-key headers, ghp_, github_pat_, sk-ant-, AKIA and npm_; matching variable names, as the backdoor's beacon did, would flag ordinary code (inferred)

## History
- 2026-11-16 b47: created from the Talisman study
- 2026-11-17 b85: Sources line from the Phorion advisory
