---
name: Lint verifiers for brittle anti-cheat patterns; waivers need a reason
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
A CI check flags pattern-based anti-cheat code in task verifiers, such as import-statement regexes and bare library-name scans, pointing to structural defenses instead; a flagged line passes only with a same-line reason of at least 10 characters.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: ci_checks/check-anti-cheat-soundness.sh; structural defenses named are encrypted golden assets, network sandboxing, removed library files, ldd checks and hash fingerprints (unmeasured)

## History
- 2026-11-17 b110: created from the swe-marathon repo study
