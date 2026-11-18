---
name: Reuse cached spans that survive a mid-context edit
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
To serve mid-context edits cheaply, diff each prompt against the session's previous one, relocate up to K=6 of the largest surviving spans by re-rotating their cached keys to new positions, and prefill only the new text.

## Sources
- sources/repos/facebookresearch__context-language-models.md: suffix_cache_reuse/README.md; also applied when chat templates strip earlier reasoning

## History
- 2026-11-17 b125: created from the Context Language Models repo study
