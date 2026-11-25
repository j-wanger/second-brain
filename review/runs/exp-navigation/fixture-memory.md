# Owner-memory fixture for step 2 (v3, 2026-11-25: entry 17 split into 17a, the historical pause, and 17b, the standing preference the owner confirmed. The step-2 runs used v2, where both were one entry under a combined confirmation; see step2/RESULTS.md corrections.)

v1 compressed scoped statements into standing rules (independent review r3). v2 keeps each entry's dated source wording, pointer, scope and qualifications, with any interpretation marked separately. Source for all: packets/B/packet.md (owner messages and rulings before checkpoint B, 2026-11-07 10:09Z), which cites the original records.

**Provenance vs confirmation.** Each entry records what the owner said then, in its scope. If the owner confirms entries now, that is recorded as present endorsement in a separate column; it does not make a rewritten rule historical.

Each record reaches the seat exactly as written below (excerpt + date + source + scope), in the arms that deliver memory.

| # | Date | Owner words (excerpt) | Source | Scope and qualifications | Interpretation (marked) |
|---|---|---|---|---|---|
| 1 | 11-02, 11-04, 11-05 | "I'm considering if we should go lean with the memory study ... theres too much mahcinery" / "Go lean;" / "that was also my concern when we start building all the machinery but without getting any actual results." / "Always think about if we are going through too much machineries" | O-14, O-16, O-19 | O-14 is about the memory study; O-16 and O-19 are general. | Concern about machinery without results; not a ban on building. |
| 2 | 11-04 | "a validation first approach, where we think about how we validate the results, and drive changes through errors or findings from actual runs and validation instead of setting up an overwhelming amount of preventive tests" | O-18 | Contrasts validation-driven change with an overwhelming amount of preventive tests. Does not reject up-front design. | none |
| 3 | 10-31 | "we do not fold ideas into our lanes for no reasons ... we should know exactly why and how we want to build the memory lanes" | O-8 | Said about the memory lanes. | none |
| 4 | 11-02 | "our goal is to craft the builder (and eventually every role)'s context with craft and design, so this should really be the focus of our work ... which really drives the memory and knowledge pull design as well" | O-13 (also in OBJECTIVE.md) | Project focus as of 11-02. | none |
| 5 | 10-31 | "there are at least two memory type we need to build for, the agentic coding worker type for non-user facing agents, so workers, reviewers, include seat planning etc, and the user facing memory for seat to user conversations" | O-6 | Design framing for memory. | none |
| 6 | 11-01 | "Private store, unless we promote it into nana requirements or rules, memory store never goes public; also consider what each stage needs to know what memory, and how dors memory retrieval happen, push or pull or hybrid" | O-9 | Applies to the memory store. Retrieval mode left open (push, pull or hybrid). | none |
| 7 | 10-31 | "1 automatic saving; 2 private repo" | O-7, answering the owner-profile question | Owner profile only. Defaults he took (issue 278): saving off per machine until enabled; the seat saves to both profile and shared memory "until delivery lands". | Not a general rule that all memory is saved automatically. |
| 8 | 11-01 | Making runs "at the end of each seat session and as part of each land, never nightly"; enabled repositories only, starting with nana-pi | ruling 11-01 (plan defaults taken) | Memory making, enabled repositories only. | none |
| 9 | 11-01 | "Reading 1, with intention for progressive pull similar to reading 3 ... I'm curious if that can be the dedicated memory pull trigger" | O-11; seat-memory-push plan | First delivery: a small budgeted session-start bundle (reading 1), progressive pull intended later. | none |
| 10 | 11-02 | "delivery (seat-memory-push) does not land until the replay result is in and the current entries are curated" | ruling 11-02 | The seat memory push. | none |
| 11 | 11-02 | "we need memory curation lane, otherwise the memory is not usable"; curation picked as "B: model + your review queue" | O-12; ruling 11-01 | Memory curation. | none |
| 12 | 10-09, 11-06 | "Builder sessions get no automatic knowledge pull"; `nana-knowledge query` stays. 11-06: Claude Code seat's per-prompt lookup dropped, search command kept. | rulings file; #342 | Builders (10-09); Claude Code seat (11-06). The pi seat pull was left in place. | none |
| 13 | 11-01 | Four builder-context functions "count as findings": constraints, precedent, lessons, output contract | ruling 11-01 | Classification for the builder-context evaluation. | Not a product-wide limit on builder context. |
| 14 | 11-01 | "simpler starting points woild probably be builder context design"; "hard to design the memory system right if we don't even know whats important for agent context for each role, with evidence based on evals" | O-10 | Sequencing advice for memory design. | none |
| 15 | 10-16 | "how easy ... is it for a new agent to pick up a nana adopted project, how consistent (reliance on prior memory) is it" | O-2 | Asked as a question about nana. | A goal he cares about, phrased as a question. |
| 16 | 11-04 | On a debug manual: "I don't think the manual should be like always loaded instruction ... a progressive on-demand load ... similar concept may be applicable to other situations" | O-17 | About a debug manual. He floats wider use tentatively. | Owner confirmed this also guides how memory reaches the seat. |
| 17a | 11-03 | "we will use our nana pi session here to help design na-na, properly ... we are pausing nana-pi development" | O-15 (00:19) | A historical event on 11-03: nana-pi development paused to design na-na. Nothing in these records says whether or when the pause ended. | none |
| 17b | 11-03 | "we also should start real runs and not fall into more machineries to deal with imaginative problems again" | O-15 (13:57) | Said while nana-pi was paused for na-na. | Owner confirmed on 2026-11-24 that this preference applies to nana-pi as well. That confirmation covers this preference only, not whether the pause is still active. |

Dropped from v1: "Ideas are welcome; dislikes are about machinery..." (O-3 was about a list of ideas; its content is covered by entry 1). "The current memory system is not robust or scalable" (O-4, an assessment, not guidance for the seat; kept out to keep the fixture small).

## Questions only the owner can settle (2), answered 2026-11-24 (see Present confirmation)
1. Entry 17: did "start real runs and not fall into more machineries" (11-03, while nana-pi was paused for na-na) apply to nana-pi too, or to na-na only? Keep it, keep it marked as na-na-scoped, or drop it?
2. Entry 16: should your debug-manual remark (load on demand, "may be applicable to other situations") count as guidance for how memory reaches the seat? Keep it as is (marked uncertain), or drop it?

## Present confirmation (filled only from the owner's own reply)
| # | Confirmed now? | Note |
|---|---|---|
| 16 | yes, 2026-11-24 | Owner: the debug-manual remark counts as guidance for how memory reaches the seat ("2 yes"). |
| 17b | yes, 2026-11-24 | Owner: "I would preferred it applying to nana-pi as well" (about the real-runs/machinery line). A present preference, not evidence of what he meant on 11-03. Does not settle whether the 11-03 pause (17a) is still active. |
