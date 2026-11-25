# production_loop.py: routing of failure-signal classes (idea close-the-production-loop; owner ruling
# sources/owner/2026-11-19-production-loop.md, amended by owner answer severity-exception-for-harness-trials = b, 2026-11-25).
#   any level A or B class with a confirmed credible current signal -> requires_containment_trial (whatever its batch
#                                              count or baseline rate: one credible severe occurrence qualifies)
#   one batch, level A or B, none confirmed  -> credibility_check: a detected candidate; a person or a recorded review
#                                              decides whether a signal is a credible failure (review/signals/credible.jsonl)
#   one batch, level C                       -> note (waits for a second independent occurrence)
#   two or more independent batches          -> trial (or established, when the rate is not above its baseline)
# Statuses say what is required, not that containment or a trial has started. Action-level consent and guards are
# unchanged; routing only decides what is examined and when.
import hashlib, json


def route(level, n_batches, confirmed):
    """The status of a signal class before the rate comparison (which applies only to 'trial')."""
    if level in ('A', 'B') and confirmed: return 'requires_containment_trial'
    if n_batches >= 2: return 'trial'
    if level in ('A', 'B'): return 'credibility_check'
    return 'note'


def confirmed_signals(rows, current_ids):
    """Signal ids confirmed credible: for each signal, its LATEST row in review/signals/credible.jsonl decides (a later
    credible:false withdraws it); the row needs class, signal, credible, by, why and at; the signal must exist now."""
    last = {}
    for r in rows:
        if isinstance(r, dict) and r.get('signal'): last[r['signal']] = r
    return {sid for sid, r in last.items() if sid in current_ids and r.get('credible') is True and all(r.get(k) for k in ('class', 'by', 'why', 'at'))}


def history_key(signs, accepted):
    """Cache key for the signed-history check: the canonical contents of every sign-off and accepted text, so any change
    (not only a change in their number) recomputes the history."""
    canon = {'signs': {k: sorted([list(x) for x in v]) for k, v in sorted(signs.items())},
             'accepted': {k: sorted([list(x) for x in v]) for k, v in sorted(accepted.items())}}
    return hashlib.sha256(json.dumps(canon, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:24]
