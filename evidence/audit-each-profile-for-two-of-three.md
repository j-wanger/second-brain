---
name: Audit each agent runtime profile for two of three risky properties
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
One row per agent runtime profile marks whether it reads untrusted input, reaches sensitive systems, or changes state or sends out; a profile holding all three fails. A builder reading untrusted repository content and writing files holds no credentials.

## Sources
- notes/items/ai-meta-com-blog-practical-ai-agent-security.md: the note's application of Meta's rule to container profiles (inferred, unmeasured)

## History
- 2026-11-17 b83: created from Meta's Agents Rule of Two post
