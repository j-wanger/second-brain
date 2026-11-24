**Plan for nana-pi as of 2026-10-02: hold the requirements machinery out of the toolkit, test the one idea from the trials that held up, and finish the current bet**

**Recommendation**

Don't put the requirements-first machinery into the nana-pi templates, skills or installer yet. That machinery is the REQUIREMENTS.md, the pytest and node trace checks, the EARS extraction pipeline, the contract headers and the code map. Change nana-pi's own practice in one small way that the trials support. Then go back to the bet Jake already ruled on: toolkit reliability for one bounded period, followed by his feel pass on the surfaces he meets every session.

Several things in the packet are the seat's reading, not Jake's intent. "The requirements-first pattern plus a living code map, both candidates for the nana-pi template" is the seat's framing. The packet says no owner request for toolkit-level adoption is recorded. The kill and promote criteria were also written by the seat, and there is no record that Jake approved them.

Jake's own words point another way:
- the priority he set: "make the nana-pi experience consistent, coherent and effective";
- his first verdict on aml-desk: "way overbuilt before the shape was confirmed";
- on 10-02: "no actionable conclusion from this prolonged machinery exercise".

On 10-01 the seat paraphrased him asking whether the research held anything on requirements-first development. That was a question, not a ruling. On 10-02 he asked for general rows and a code map in aml-desk. That shows interest within aml-desk only, again in the seat's paraphrase.

Even the seat's own test fails. The promote rule was "two of three features caught a scope or test gap at the requirement step". The score was rows 0 of 5, review 2, Jake's use 3. Putting this into copier templates now would add a third contract layer next to the spec skill and the lane brief draft. Every consuming repo would then have to re-sync it. That works against "coherent", and it is exactly the kind of build Jake called overbuilt.

**What the trials did show**

Three findings are worth keeping:

1. **A one-time audit pays off.** The first extraction pass found real defects in both repos. In basketball-geek it found a script that bypassed the shared throttle, 13 unstated rails and a false README claim. In aml-desk it found 272 of 404 tuning literals inline and two modules of about 1,500 lines. These came from a one-time audit, not from keeping a requirements file up to date.
2. **Using the output beats review.** Jake's use found 3 gaps and review found 2. Running the tool found two defects within an hour that three review rounds had missed. The seat itself wrote that it "built and reviewed for a full day without once running the engine on the question." This lines up with the 09-16 audit: build-before-direction-settles and review volume are the main ways money is overspent.
3. **Only rows Jake would check are useful.** Jake asked, "is there no requirement about matchup analysis against top teams?" That suggests the rows he values describe the answers he reads, not how the engine works internally. This matches the seat's second hypothesis, but rests on one data point.

**Keep, change, add, cut**

- **Keep:**
  - the spec skill (per-task, dies at close);
  - the lane brief draft;
  - the objective and priority line;
  - the 3-round review cap and review ledger;
  - the templates' post-edit checks and 500-line cap;
  - the root `npm test`.

  These are the reliability bet's surfaces, and most have not yet been judged by Jake. Changing them before his feel pass would put more unjudged work in front of him.
- **Change, in nana-pi's own practice:** add one line to the lane brief template's doneWhen. Before the first review round, the worker runs the change against the real use case and records what it saw. For a toolkit lane that means a real session, a real `nana-setup project` on a blank folder, or the real session-start block. It is cheap, it adds no new artifact, and it addresses the measured review cost.
- **Add, conditionally and outside the toolkit:** keep running the requirements trial in basketball-geek and aml-desk as product-repo practice. In aml-desk the rows are doing real work: the C10 and C11 sealed-tunable rulings, and the honest violation list for the retune sprint. Leave them there.
- **Cut or defer:**
  - porting `conftest.py` or `requirements-trace.lib.mjs` into templates;
  - a toolkit code-map generator;
  - any skill that writes REQUIREMENTS.md.

  The aml-desk ledger found six rows that overclaimed `implemented`. So a green trace check means less than it looks. Shipping it as a default would ship false confidence.

**Main tradeoff**

Waiting means each repo might rebuild its own requirements rails, which hurts toolkit consistency. aml-desk and basketball-geek already differ. Porting now would freeze an unproven design into every consumer through `copier update`, for a part that has caught 0 of 5 gaps. It would also take the bounded reliability period for something Jake did not choose. Two different local trials cost less than one wrong default shipped everywhere.

**Main uncertainty**

Jake's actual intent is unclear. His 10-01 framing, as the seat recorded it, was: "a long-lived project evolves its REQUIREMENTS, tests are the design act that binds code to them, and per-task specs die at task close." That may be how he wants every nana project to work. If so, "consistent and coherent" could later mean one requirements convention across repos, and my deferral would only be a delay.

The second uncertainty is sample size. Five features is too few to reject requirement rows. The output-and-metric framing has not been tested before work starts.

**What would change this recommendation**

- **Jake says he wants it toolkit-wide.** If he states directly that requirements-first is how nana projects should work, I would switch to designing one coherent model. REQUIREMENTS.md outlives tasks, the spec or lane brief cites row IDs in doneWhen, and the spec skill keeps its per-task role. I would still ship it as an opt-in skill before making it a template default.
- **The pre-registered rows work.** If in the next 2 or 3 product features they catch at least 2 gaps before Jake's use or review does, I would port the Python trace plugin as the promote rule says.
- **Both repos converge.** If both repos settle on the same row format and trace rule without being told to, that is a sign a shared version would remove friction rather than add it.

**Smallest test**

Run one basketball-geek feature with a half-day appetite. The best candidate is the one Jake already asked for: matchup analysis against top teams, with free-agent eligibility and salary under the $201M cap.

1. **Before any code**, write 3 to 6 rows as outputs Jake reads or metrics he can lose on. Examples: every listed player is a real free agent as of today; every recommendation shows its cap impact; matchups cover each top-N team with a stated metric. Tag the tests to them with the existing plugin.
2. **Run the engine on the real question** and give Jake the answer before any review round.
3. **Record where each gap was found:** at the row step, in review, or by Jake's use. Also record the cost in worker dollars and review rounds.

Raise one blocking ask with Jake, within the three-ask limit. Does he want requirements-first considered at the toolkit level at all, and does he accept the seat's kill and promote criteria as the decision rule?

**How to read the result**

- **It worked** if the row step catches at least one gap Jake would otherwise have caught, his corrections on delivery drop from three to at most one, and the feature uses no more review rounds than recent features. Two such features meet the promote rule.
- **It failed** if the rows catch nothing again and Jake still finds the gaps. Then apply the kill rule in basketball-geek, keep the extraction pass as an occasional audit only, and keep it out of nana-pi.