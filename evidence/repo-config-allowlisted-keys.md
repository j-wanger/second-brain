---
name: Let reviewed-repo config set only allowlisted keys
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Treat settings files in the code under review as untrusted: a shared allowlist lets them set only safe keys, so they cannot point file loading at host paths, redirect output sinks or supply prompt templates.

## Sources
- sources/repos/The-PR-Agent__pr-agent.md: config_security.py; skill paths stay host-only so a malicious repo cannot pull files such as ~/.ssh into the prompt; unmeasured

## History
- 2026-11-17 b106: created from the PR-Agent repo study
