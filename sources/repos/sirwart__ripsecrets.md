---
repo: sirwart__ripsecrets
url: https://github.com/sirwart/ripsecrets
commit: 34c9e03cfa9a0b2c4576dcce6bd624e743c1c355
studied: 2026-11-16
files_read: [README.md, src/matcher/p_random.rs]
---
A local-only Rust command-line secret scanner meant to run as a pre-commit hook, combining known-key regexes with a probability test for random-looking strings.

## Nothing general
It is a general developer-security tool with no agent, context or evaluation mechanism of its own.
