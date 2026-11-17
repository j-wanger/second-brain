---
repo: betterleaks__betterleaks
url: https://github.com/betterleaks/betterleaks
commit: 62e687f732b8cd8a21e3e57926c07185e3649208
studied: 2026-11-16
files_read: [README.md, docs/config.md]
---
A secrets scanner (successor to Gitleaks) for git history, filesystems, SaaS sources and container images, with rule-defined validation, credential analysis and revocation. Almost all of it is outside agent engineering; the one in-scope part is how it uses an LLM as a classifier inside a validation pipeline.

## Items

### 1. instance: An LLM verdict is treated as advisory: a positive model classification maps to "needs_validation", never to a confirmed result, unless a live service authoritatively verifies it (unmeasured).
file: `docs/config.md`
> Treat positive model output as `"needs_validation"` unless the credential was
> authoritatively verified through a live service.
file: `docs/config.md`
> r.status == 200 && r.body contains "VERDICT_SECRET" ? {
>   "result": "needs_validation",

### 2. instance: Data sent to a third-party model is minimized: only an obfuscated candidate goes to the provider, while context and paths stay in local filters (unmeasured).
file: `docs/config.md`
> Provider programs see credential material only. Occurrence-based classification
> belongs in local filters; context and paths are not provider inputs. The example
> below assesses only the obfuscated credential and cannot establish liveness.
file: `docs/config.md`
> let obf_secret = strings.obfuscate(finding["secret"]);
