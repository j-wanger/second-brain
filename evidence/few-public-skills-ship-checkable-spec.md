---
name: "About 1% of sampled public skills shipped a machine-checkable spec"
status: dropped
kind: finding
attached_to:
  - {to: vet-skill-by-full-content, as: evidence+}
---
In a random sample of a public skill registry, 9 of 966 gradeable skills (0.93%, 95% CI 0.49-1.76%) shipped any machine-checkable behavioural spec; a confirming run found 9/389, 2.3%.

## Sources
- sources/repos/veriker__relyable.md: demos/self_spec/CLAWHUB_SAMPLE_RUN.md; sample frame of 8,939 slugs from search, not the full catalog; counts a shipped spec, not a passing one

## History
- 2026-11-18 b162: created from the relyable repo study; a skill rarely carries anything that would let an installer check it
- 2026-11-18 f-b162: dropped (verifier b162, log 21503): a rate of shipped behavioural specs says nothing about payloads hidden in a skill's body, which vet-skill-by-full-content is about, and no held idea states checking a skill's behaviour before use; prevalence with no idea it bears on is not stored (store_gap, precedent f-b150)
