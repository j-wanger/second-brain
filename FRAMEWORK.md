# Second brain: progress and framework

Date: 2026-11-15. Status: working draft from one design session. Nothing here is built yet.

Each item is marked by how firm it is:

- **Decided**: Jake stated it.
- **Provisional**: proposed during the session or found in an exercise, not yet confirmed.
- **Open**: unresolved.

## 1. Where this started

- nana-pi was assessed from its repo and history, then frozen. Jake does not fully accept that assessment: nana-pi produced good results in work repos that the assessment could not see.
- The real tension is two aims pursued at once: learning and automation. Jake does not want to give up his own understanding, and he also wants to keep building and experimenting almost autonomously.
- The fix is to separate the two but keep them connected, by rebuilding knowledge-wiki as a second brain.

## 0. Current scope (decided 2026-11-15)

Agentic-engineering topics only. The aim is to test three things: that the shape works, that it scales, and that the content stays consumable by Jake.

## 2. Purpose (decided)

The second brain has two jobs:

1. Help Jake organize and develop his understanding of subjects.
2. Serve agents, so they align to his understanding and thinking as much as possible.

Its organization must fit how Jake thinks and approaches problems. A generic framework is not acceptable.

Three tiers sit behind it:

- Jake's own understanding.
- Extended understanding, produced by agent research.
- Projects and work, built on both.

Jake keeps consuming extended knowledge to make it his own, first in areas critical to current projects.

## 3. How Jake approaches a new idea (decided)

He asks four questions:

1. What can this be used for?
2. What other concepts relate to it?
3. How can we use it?
4. What can we try?

Open: whether there are other questions he habitually asks. Each one would become an edge type.

## 4. The model: two layers

Decided: the second brain is a graph with nodes of different types and edges of different types.

Decided (2026-11-15): it has two layers.

- **Brain layer**: generalizable knowledge only. No project, no person, no state about Jake. A concept statement must hold for anyone building agentic systems.
- **Consumption layer**: everything about Jake. His projects, how concepts apply to them, verification of his systems against concepts, and his read and sign-off state.

Decided (2026-11-15): concepts form a hierarchy. A sub-concept is a special case of its parent (for example, "check memory rules with code" under "deterministic first").

### Brain layer

| Node | What it is |
|---|---|
| Source | An article, paper, repo or log |
| Implementation | One concrete instance of an idea, found in a source |
| Concept | The idea behind several implementations, stated once and refined over time |
| Problem | Something a concept can be used for (a hub) |

| Edge | Connects | Comes from |
|---|---|---|
| `stated_in` | Implementation → Source | provenance |
| `realizes` | Implementation → Concept | extraction |
| `parent` | Concept → Concept | hierarchy: the child is a special case of the parent |
| `used_for` | Concept → Problem | question 1 |
| `supports`, `contrasts`, `borrows_from`, `overlaps`, `bounds` | Concept → Concept | question 2 |

Provisional: a concept has at most one parent, so the hierarchy is a tree Jake can read top-down; other links between concepts are relations. A child's statement says only what it adds to its parent.

### Consumption layer

| Node or record | What it is |
|---|---|
| Project | Jake's own work |
| Experiment | Something to try |
| State | Jake's read and sign-off state per concept. Stored in the Concept Atlas page's database (collection `state`, one document per concept slug: state, the exact statement agreed, time). Agreed holds only while the current statement equals the agreed one. |

| Edge | Connects | Comes from |
|---|---|---|
| `applies_to` | Concept → Project | question 3 |
| `tested_by` | Concept → Experiment | question 4 |
| `verified_against` | Jake's implementation or tool → Concept | downstream checking |

Provisional (inferred from the layer rule, not stated by Jake): Jake's own systems are not implementation lines on a concept; they appear in the consumption layer, as `applies_to` and `verified_against`.

## 5. Process

1. **Ingest** a source.
2. **Extract** its implementations and every concept in them. Decided: no relevance filter at this step, because any concept may be consumed later.
3. **Link** each concept to problems (the hubs) and place it in the hierarchy. Links to projects belong to the consumption layer.
4. **Resolve** wherever concepts meet at a hub. Decided: agents do this on their own.
5. **Refine** the concept's statement across its implementations. The refined statement is "our understanding".
6. **Consume**: a separate track about Jake (section 7).
7. **Sign off**: Jake agrees the concept explicitly.
8. **Build or verify** downstream applications and tooling against agreed concepts.

## 6. Resolution

Decided:

- The store must hold enough to resolve different concepts that link to the same problems or projects.
- Resolution means both identity (are these the same thing?) and reconciliation (how do different ones stand to each other?).
- Names prove nothing. Concepts with the same name are still compared on content.
- The output of resolution is a refined concept, not a verdict about two implementations.

Provisional:

- Identity comes before reconciliation.
- Minimum on a concept, for identity: names and aliases, sources, and for process-type concepts the input, operation and output.
- Minimum on a concept-to-hub edge, for reconciliation: which part of the problem it addresses, conditions, evidence, cost.
- Identity is not yes or no. Partial overlap is a valid outcome.
- Hubs need resolving too, or concepts attached to differently named problems never meet.
- A merge keeps every alias and source, records why, and is reversible.

## 7. Concept lifecycle and consumption

Decided (2026-11-15, revised): "Used" is removed. Jake's explicit sign-off is the sign of consumption.

| State | Meaning |
|---|---|
| Proposed | Agents extracted and refined it |
| Read | Jake has actually read it |
| Agreed | Jake signs off explicitly. This is consumption. |

Jake does not write notes. Agents write everything. His part is reading and signing off.

Decided (2026-11-15): any rewording of an Agreed concept's statement disqualifies the sign-off; the concept returns to Read and Jake sees the diff. So:

- A concept keeps its vocabulary and structure across refinements. Edits are minimal: change the words that must change, keep the rest.
- Every statement change is logged with the statement before and after, so it can be diffed.
- A change too large to diff cleanly is a sign of a different concept, not a refinement.

## 8. Worked example

Source: "The Components of Agent Memory" (Anthropic, 2026-11-06).
Implementations compared: dreaming, from the article, and the consolidate and absorb skills in knowledge-wiki. nanaclaw and nana-pi supply further instances for concept 5.

| # | Concept, as refined | Article | Jake's systems |
|---|---|---|---|
| 1 | Capture now, organize later. Recording and organizing are separate jobs at separate times. | Dreaming runs offline over logs | Append-only episodic log; consolidate and absorb run later |
| 2 | Knowledge moves between layers, both ways. Up as it proves useful; detail back down, leaving a link. | Moves up and down | Up only, with a review status per stage |
| 3 | Anything derived must be checkable against its origin. | A wrong note was fixed against the transcript | Checked when written; no later re-check |
| 4 | A note is a bet on future usefulness. Few well-chosen notes beat many. | Notes framed as predictions | Captures by type: decisions, patterns, lessons |
| 5 | The always-loaded layer stays small: an index and pointers, not content. | Costs tokens every session; errors spread | nanaclaw's always-loaded slot; nana-pi's start-file budget |

Status of all five: proposed and shown to Jake; none agreed.

Verification of knowledge-wiki against these concepts found two gaps: no downward movement (concept 2) and no later re-check against the origin (concept 3). This shows the downstream use of concepts as a yardstick.

Experiments suggested by the article:

1. Run a consolidation pass over this conversation, then check the notes against the transcript.
2. Compare graph against plain search on Jake's own corpus, with half the questions needing several documents.
3. Give an ingest agent a purpose statement instead of fixed rules, on the same three articles, and pick blind.

## 9. Tried and set aside

- **Six depth layers per concept** (what, why, how, limits, links, stance). Generic, and it filed the article without helping Jake learn it.
- **Jake writing his own notes, with a promotion gate.** Not scalable.
- **A pairwise verdict as the output of resolution.** It belongs downstream, as a verification result.
- **A relevance filter at extraction.**
- **Early storage schema** (markdown as source of truth, an append-only event log, a derived search index, evidence grades per claim). Jake called it a good start but not the main design question. Kept as provisional.

## 10. Open questions

1. What counts as "read": the agent's short statement of a concept, or the source itself? Being shown something is not reading it.
2. Closed: "Used" removed.
3. Provisional (inferred from the revision, not stated by Jake): prior knowledge counts. Jake can agree a concept directly, whatever its origin.
4. May agents build on concepts that are not yet agreed, marked as provisional?
5. Closed: yes. Rewording disqualifies Agreed (section 7).
6. Who creates and maintains problem hubs? Hub formation also tests the hierarchy: do problems need a hierarchy too?
7. How is the graph stored?
8. Resolved: the na-na research repo is at ~/na-na-research (1,398 item notes, coverage.jsonl). It is the seed corpus.

## 11. Next steps

1. Jake gives one real example of a concept he has truly consumed: where he read it and where it later showed up in his work. This grounds questions 1 to 3.
2. Exercise 3: hub formation. Attach the five concepts to problems and projects and see whether hubs form cleanly.
3. Run a second source through the process, to test that it refines existing concepts instead of adding rival nodes.
4. Only then fix the schema and storage.

## Sources

- The Components of Agent Memory: https://www.anthropic.com/research/components-of-agent-memory
- knowledge-wiki: https://github.com/j-wanger/knowledge-wiki
- nana-pi: https://github.com/j-wanger/nana-pi
