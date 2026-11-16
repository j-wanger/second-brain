---
name: Plant canary secrets where malware looks, and check the output
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Put canary files at the paths a credential hunt searches (such as .npmrc, .env, id_rsa) inside the agent's container, check none appears in what is copied out, and assert env and mounts hold no secret-shaped values.

## Sources
- notes/items/blog-gitguardian-com-the-nx-s1ngularity-attack-inside-the-credential-leak.md: proposed by the note author, not tested

## History
- 2026-11-16 b10: created from the Nx s1ngularity incident analysis
