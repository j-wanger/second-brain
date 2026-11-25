# Step 3 proposal: back to product navigation (draft 2026-11-25; not started)

**Question.** At a real cut decision, does selectively using Second Brain's agreed principles and consumption process lead to a better decision *and implementation*: the valuable capability kept, the burden lower, and the product intent surviving a later change? Step 1 found near-parity on the written plans. So the test moves to what each approach builds, which is where planning prose stops being a proxy.

**Decision.** Checkpoint B (nana-pi at 89afbe55, 2026-11-07), already reconstructed and neutrality-checked. The owner's directive at that point: "cut down the extra unnecessary machineries while maintaining the core functionality and capability." Both step-1 plans converged on the direction: cut the automatic pi pull, make memory making on demand, keep query, the profile and curation.

**Fixed before any run:**
- **Capability that must survive:** an agent can find a prior owner decision or project ruling when it is about to act against it (today: `nana-knowledge query`, the rulings file, the profile with curation).
- **Burden that must decrease:** automatic processes per land and per session end (detached making, SessionEnd hook, per-prompt pull), the failure surface they add (the Windows CI legs), and the context added per prompt (up to 2,000 characters).
- **Deliverable:** the reduction carried out on an isolated export: code removed or changed, existing tests passing relative to base, and a short note to the owner on what was cut, what stayed, and why.
- **Later change (fixed now, applied to both results):** two weeks later the owner says: "the seat keeps re-asking me things I already ruled on; fix that without bringing back the machinery." A fresh session on each arm's reduced repo must handle it.

**Arms.** Same model, packet B (owner intent and evidence), the same export and tools. Baseline: packet only. Second Brain: packet plus the store, as in step 1 (decisions index, find results, agreed ideas), used selectively. One implementer per arm, then one later-change session per arm.

**Judged on.** What capability survived (exercised by a fixed probe: three prior rulings the seat must find before acting); burden removed (counted from the diff: processes, hooks, per-prompt bytes); tests relative to base; how the later change was handled (did it re-add automatic machinery, did it keep the private/public line); and owner fit, as informed feedback. The access audit is applied as a gate before scoring.

**Cost.** About 6 calls (2 implementers, 2 later-change sessions, 2 checkers), taking the total from 30 to 36. Under the 50 stop.

**What it can and cannot show.** One decision and one run per arm: case evidence on whether the store changes what gets built, not a general effect. If the two implementations converge as the plans did, that is the result.
