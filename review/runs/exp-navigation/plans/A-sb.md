**Plan for nana-pi as of 2026-10-02: what the requirements-first trials should change**

**Recommended direction**

Don't add the requirements-first machinery to the toolkit yet. The machinery is the standing REQUIREMENTS.md, the trace plugin and the contract headers. Keep the two trials running inside basketball-geek and aml-desk until their own kill and promote criteria decide them. In nana-pi, make one small change to an existing piece: the spec skill and the lane brief. That change targets the failure the trials actually exposed, which is not the one the requirement rows were built to catch.

Start with what Jake has said himself, as opposed to what the seat wrote:
- His objective is "build products with agents, with nana-pi as the shared toolkit AND experience." His priority is to "make the nana-pi experience consistent, coherent and effective." His current bet is "toolkit reliability (tranches 1–2) for one bounded period."
- His complaints are consistent. On 09-18 he said aml-desk was "way overbuilt before the shape was confirmed". On 09-16 he said agents "choose the incorrect priorities and overspend". On 10-02 he said there was "no actionable conclusion from this prolonged machinery exercise".
- He asked whether the research covered requirements-based development, and he asked for general requirements in aml-desk. Both requests are recorded only as the seat's paraphrase, and both are scoped to a product repo.
- Nothing records Jake asking for this practice in the toolkit. "Candidate for the nana-pi template" is seat text. Porting it now would put an unproven practice into every consumer during a period set aside for reliability. That is the overbuilding pattern he has already named.

The trial's own numbers point the same way. The promote criterion was "two of three features caught a scope or test gap at the requirement step". The score is 0 of 5 by rows, 2 by review and 3 by use. The requirement rows did pay off once, on day one, but as an audit: the extraction found the throttle bypass, the unstated rails and the false README claim. In aml-desk the payoff was also audit findings: R-600 and R-601 violations and oversized modules. One-off audits of that kind can be run without a standing file in every template.

Jake's three corrections in basketball-geek were "None of the players you listed are actually FAs", "You're not considering salary" and "is there no requirement about matchup analysis against top teams?" All three are about outputs the user reads, or metrics he can lose on, that nobody wrote down before the work started. The seat reached the same conclusion: "engine-behavior rows are tests wearing a requirement's clothes."

The store supports this reading. Its owner-agreed idea `review-checks-correctness-not-need` says reviewers check whether code is correct, not whether it should exist, so the premise has to be checked at plan time against the owner's words. The proposed decision verification/1 asks for a written definition of done that includes a premise check quoting the owner and a list of cases the task leaves unstated.

**Keep, change, add, cut**

- **Keep:**
  - The spec skill's nine-section contract.
  - The lane brief, including its appetite and its NOT list.
  - The review cap of 3 rounds.
  - The reliability bet and nana-pi's existing root test suite as its own acceptance mechanism.
  - Both product-repo trials, unchanged and running to their criteria. The basketball-geek kill criterion is close to firing; let it fire if the next features confirm it.
- **Change:** Add one short required section to the spec skill and the lane brief, called "Owner question and the outputs that answer it". It holds:
  - the owner's request, quoted;
  - the outputs he will read, and the metrics or constraints he can lose on (for basketball-geek: free-agent status, the $201M cap, matchups against top teams);
  - one exit criterion: before review round 1, the product has been run on that question and the output recorded.

  The second part puts in a shared place the lesson "the seat built and reviewed for a full day without once running the engine on the question." Applying a correction at the moment it matters, as a check that can send work back, is an owner-agreed idea (`enforce-advice-at-action-points`). The spec skill is the shared point every product task passes through (proposed decision improving-the-harness/1).
- **Add, only as a recorded note for later:**
  - If any requirement-trace mechanism is ever ported, an `implemented` status cannot rest on the trace check alone. aml-desk showed workers overclaiming `implemented` on six rows. A check that only finds a `req:` marker does not show that the test pins the clause.
  - Each row needs a checker that works from intent, not from the code (agreed: `checker-sees-intent-not-code`, `score-each-demand`).
  - aml-desk's generated code map (`code-map.mjs --check`) has the right shape for a later template piece: generated from the code and checked against it (agreed: `hand-notes-hold-what-rarely-changes`). The 40 hand-written contract headers are the part likely to drift.
- **Cut:** Don't add requirements-first practice to nana-pi's own development. Its pain points are review cost, a known flaky test and surfaces Jake has not yet judged, and none of them is a missing requirements set.

**Where the store does not fit well.** Most of its verification evidence comes from coding tasks with checkable outputs. Jake's misses were judgment calls about what an analysis must contain. Tests catch those poorly, and the premise check is only as good as the questions the agent asks. The store's own research cuts against heavier specs too: more spec detail raised cost (about +30%) with no effect on solve rate. That is a reason to keep the new section to a few lines.

**Main tradeoff**

Holding back the port leaves the product repos inconsistent with each other: one uses EARS rows plus pytest, one uses `// req:` plus a code map, and the rest use neither. That sits uneasily with a priority that literally says "consistent". I would accept the inconsistency. Making an unvalidated practice uniform spreads its cost before anyone knows its value, and the inconsistency is confined to two trial repos that are labelled as trials.

**Main uncertainty**

The kill criterion may be measuring the wrong thing. Requirement rows may pay off over a longer horizon than one feature: protection against regressions, or making the codebase readable and retunable for agents in aml-desk's synthetic-data sprint. Five features over two days cannot show that.

**What would change my recommendation**

Any one of these would justify porting a minimal, opt-in piece (the pytest plugin or the code map), not a default:
- In aml-desk's next sprint, the R-600 to R-610 rows or `code-map --impact` are consulted, and they catch a regression or an off-contract change that review missed.
- Two of the next three basketball-geek features catch a gap at the requirement step.
- Jake says in his own words that he wants requirements in the toolkit.

Evidence the other way: if the new owner-question section catches nothing that Jake later corrects, it is ceremony and should come out.

**Smallest test**

One lane with a small appetite. Add the "Owner question and the outputs that answer it" section and its exit criterion to the spec skill and the lane brief, as roughly 15 lines in total, with no new files or scripts. Then use the spec on the next three basketball-geek features the trial already expects.

Before starting, write down what will be counted for each feature: the gaps caught at the owner-question step, the gaps caught in review, the gaps Jake catches when he uses the output, and the number of review rounds.

It worked if at least two of the three features have a gap caught at the owner-question step that would otherwise have reached Jake, Jake's corrections fall below the 10-02 pattern of three, and review rounds per feature do not go up. It failed if Jake still finds the gaps first. In that case, remove the section and treat the premise-check idea as not effective for this setup.

None of this needs a blocking ask. Put one line in HANDOFF's "Open for Jake" list: "Do you want requirements-first practice in the toolkit at all? The trial is scoring 0/5 by rows, and the porting idea came from the seat, not from you."