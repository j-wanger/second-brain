---
type: owner
date: 2026-11-26
decision: harness-engineering/1
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness1-pending-question.md, aligned to the displayed punctuation and Markdown)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/1: which work ordinary code does, and which uses a model

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 1 of 11: which work should ordinary code do, and which work should use a model?**

The harness is the software around the model that runs tools, manages work and checks results.

I recommend:

- Choose by what the step needs to accomplish. Use ordinary code for clear rules and mechanical operations it can perform reliably, such as parsing, arithmetic, applying an edit or saving an approved result. Use a model when interpretation, generation or judgment supplies a needed capability or a worthwhile improvement. A fixed input format does not make every judgment mechanical, and free-form input does not rule out useful code.
- Prefer a simpler adequate method and compare reasonable alternatives when the choice matters. An existing script, search method or direct operation can be a useful baseline; there is no requirement to build a complete code alternative before trying a model. Assess required quality, reliability, total cost, response time and maintenance. Code is not free or automatically correct, and a model does not have to win every metric to be useful.
- Put reliable, inexpensive checks before costly work when they can establish that it is unnecessary or invalid. Check what the filter misses as well as what it catches; a cheap heuristic must not silently exclude legitimate work or hide a needed model judgment. Required safety guards retain their separate enforcement and cannot be bypassed merely to save time or improve a score.
- Define which records actually must persist for the product. Once an authorized required write is due, the workflow must ensure it is completed or clearly reported as pending or failed; do not rely solely on the model remembering an optional tool call. A model may select or draft information, and a tool may perform the write, provided the surrounding workflow checks the required result. Existing adequate records can suffice; no duplicate save, new background service or automatic admission of generated memory is required.
- Check the real destination and result before claiming something was saved. Handle interruptions and retries without silently losing required data, duplicating consequential actions or confusing an attempted write with a completed one. Keep provenance, admission, access, retention and authorization boundaries already agreed; automating a write does not grant permission for its contents or destination.
- Judge the combined workflow on representative work, including cases that need interpretation, cases code can settle, misleading cheap filters, missing writes and storage failures. Keep uncertainty about untested behaviour explicit. This decision chooses how individual steps are performed; it does not require scripting every part of an agent’s investigation.

I would replace the draft’s mandatory code-first build and per-model-call comparison requirements with this proportionate approach. I would also replace its ban on model-initiated write tools with a requirement that necessary persistence is actually ensured, and repair the check to assess failures individually rather than count missing baseline notes.

**Agree with these refinements?**

## The owner's answer, exactly
agreed

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. It grants no permission for the contents or destination of any write. Not yet recorded in the Atlas (theme closeout).
