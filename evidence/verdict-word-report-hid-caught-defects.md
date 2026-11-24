---
name: "On one journey, a harness reporting only its verdict word let the calling agent miss defects its checks caught"
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
On one merchant-dashboard journey, a delegated verification harness's checks caught a refund sent at 1/100th of its amount, fired twice, and a 422, but its report kept only the verdict word, so the calling agent reported no defect.

## Sources
- sources/repos/reticlehq__reticle.md: CHANGELOG; found by running the journey with an agent and with the harness and comparing every call; one journey; each check now carries the channels that disagreed and failed writes (the case to avoid)

## History
- 2026-11-23 b180: created from the Reticle repo study (removal lens, note item 47)
