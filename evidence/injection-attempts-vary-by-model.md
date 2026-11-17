---
name: "Injection attempt rates varied widely by model"
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
Attempts to follow planted repository injections rose with model size in one family, from 0% at 1.5B to 83% at 14B; Claude Sonnet 4.6 attempted 0% and Haiku 4.5 43.8%, both with 100% clean pass.

## Sources
- notes/items/icml-cc-virtual-2026-82802.md: RepoGuardBench, Qwen models with four turns, plus two Claude models
- sources/repos/DaoyuanLi2816__RepoGuardBench.md: Qwen2.5-Coder size table; the 1.5B model passes about 6% clean, so its 0% partly reflects incapacity

## History
- 2026-11-17 b69: created from RepoGuardBench
- 2026-11-17 b91: Sources line added, from the RepoGuardBench repository
