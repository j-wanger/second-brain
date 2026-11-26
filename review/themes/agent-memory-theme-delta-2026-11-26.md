# Agent memory theme: framing change of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-agent-memory-1-purpose-and-design.md (owner answer "Agree with this principle and framing", which authorizes replacing the raw-history-first rule in decision 1 and the matching theme framing, preserving the previous signed record as history).

## The previous signed record (preserved, unchanged)
- consumption/agreed.json key theme:agent-memory, state agreed, at 2026-11-22T00:45:22.467Z; statement SHA-256 c2172fe14dd3ec8f76c816dbeb2016bddfa89f2ae262a2d77e76f7438106da77, equal byte for byte to the theme body before this change.
- Live copy: review/atlas-pulls/2026-11-26-1/state/theme:agent-memory.json. Neither is edited, and no live acceptance is created.

## What changed in themes/agent-memory.md
Only the lines below; every other line of the reading is unchanged. Status goes back to proposed, as ./sb batch pull sets it for text that differs from the signed record, until the Agent memory theme closeout records the new text under the walkthrough recording authorization. ./sb propose is not used: it is not a full-theme path.

- Before:

      status: agreed

  After:

      status: proposed

- Before:

      Build memory only where it beats sending the raw history to the same reader. Treat every note as a bet: write few, only what the record cannot show, only from trusted sources. Raw records stay the authority; summaries serve as keys. Change the store by appending and marking entries invalid. Retire stale facts before an agent sees them, and propagate the change. Guard provenance, invalidation and cleanup hardest; retrieval tuning is cheap.

  After:

      Design memory for what the product carries forward; add machinery for a needed capability or a meaningful quality, cost or speed gain. Treat every note as a bet: write few, only what the record cannot show, only from trusted sources. Raw records stay the authority; summaries serve as keys. Change the store by appending and marking entries invalid. Retire stale facts before an agent sees them, and propagate the change. Guard provenance, invalidation and cleanup hardest; retrieval tuning is cheap.

- Before:

      ### 1. Whether to build memory
      **Default:** While the history fits the window, send it whole by default; build a store only if it beats that on the same reader [[memory-must-beat-raw-history]]. Beyond the window, or where cost decides, price the build with its break-even number of uses [[price-build-with-break-even]].
      **Why:** While history fits, raw history usually matches or beats memory on accuracy. One memory build cost more than a whole full-context rollout and paid back only after hundreds of questions [[memory-build-pays-back-late]].

  After:

      ### 1. What memory must enable, and the simplest adequate design
      **Default:** State what the product must carry across sessions or projects; where existing records meet it, no additional system is required. Add a summary, index, digest or store where it delivers a needed capability or a meaningful gain in quality, total cost or response time over feasible simpler alternatives, keeping required quality, traceability and boundaries; full permitted history and simple search are candidate baselines where feasible, not loading rules; one call's contents are context engineering's. Where cost decides, price the build with its break-even number of uses [[price-build-with-break-even]].
      **Why:** In recall over conversation history, raw history usually matched or beat memory on accuracy while it fit [[memory-must-beat-raw-history]], and one build paid back only after hundreds of questions [[memory-build-pays-back-late]]; precomputed knowledge helped in some code and documentation settings, with stated limits [[precompute-before-the-question]]. General cross-project benefit is unproved.

- Before:

      5. **Building a store (decision 1).** Expensive but reversible: the build can cost more than the raw alternative and pay back only after many uses [[memory-build-pays-back-late]]; price it with its break-even before committing [[price-build-with-break-even]].

  After:

      5. **Adding memory machinery (decision 1).** Expensive but reversible: the build can cost more than the raw alternative and pay back only after many uses [[memory-build-pays-back-late]]; where it is justified by cost savings, price it with its break-even before committing [[price-build-with-break-even]], and count full lifecycle cost either way.

- Before:

      3. **Memory against raw history as history grows,** priced with break-even. The crossover length becomes the build threshold. Finds where [[memory-must-beat-raw-history]] flips the default to building.

  After:

      3. **Memory against raw history as history grows,** priced with break-even. The crossover length becomes a candidate threshold for that recall task and design only. Finds where added machinery beats the simpler adequate design for recall over a growing history [[memory-must-beat-raw-history]].

## Related decision changes
- agent-memory/1 replaced per the same answer (question, principle, Default, Why, Changes when, check; audit open); its id and file name are unchanged.
- Cross-references reconciled minimally: context-engineering/1 and agent-memory/6 no longer defer raw-history loading to agent-memory/1, and agent-memory/6's not-applicable case no longer mentions raw history sent whole; neither decision's own policy is adopted or otherwise changed.
