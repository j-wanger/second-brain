---
name: Resume a run all or nothing on matching inputs
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Reuse an interrupted run's checkpoints only if input, rule and repository hashes all match; any mismatch rejects the whole resume, and so does a provider or model that changed implicitly through config or environment.

## Sources
- sources/repos/alibaba__open-code-review.md: session/resume_identity.go; mixed results would leave no field telling the two inputs apart
- sources/repos/theseus-labs-rsi__SelfImprove-Bench.md: rsi_methods/AHE/AHEAdaptor.py and benchmark/RESUME.md: a self-improvement run checkpoints per committed task and binds model, reasoning effort, endpoint, method config and the evolved tool and prompt files; any change refuses recovery (unmeasured)

## History
- 2026-11-17 b112: created from the open-code-review repo study
- 2026-11-18 f-b159: Sources line from the SelfImprove-Bench repo study (verifier b159, log 21205): refusing a resume when any bound setting or evolved file changed is this technique; the near-duplicate refuse-resume-on-changed-evolved-files dropped; statement unchanged
