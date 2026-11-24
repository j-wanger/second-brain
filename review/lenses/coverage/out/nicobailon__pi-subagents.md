---
repo: nicobailon__pi-subagents
lens: coverage
---
## Items

### technique: pi-subagents lets child sessions use the cheaper-to-write 5-minute prompt-cache tier while the parent keeps the 1-hour tier, since short-lived children rarely idle long enough to claim the longer window
file: `docs/configuration.md`
> Anthropic prices a cache write by the retention it is asked for: the 1h tier costs more per write than the 5m one. A parent that keeps a long-lived conversation earns that back by surviving idle gaps, but children are short-lived and rarely idle long enough to claim the longer window, so on a wide fanout the higher write price is paid without the benefit:
file: `CHANGELOG.md`
> - Add `PI_SUBAGENT_CACHE_RETENTION` to set a prompt-cache retention tier for child sessions only, so a parent on the 1h tier can keep children on the cheaper-to-write 5m tier they are too short-lived to benefit from. Unset by default, leaving children on the parent's retention. Spawned children take it through the launch environment; in-process children pin it per request on their own session rather than on shared process state. Thanks to [@johnwards](https://github.com/johnwards) for #2190.
decision: harness-engineering/11 (mechanism): Pay for keeping a cache alive across idle time only where idle gaps are likely: long-lived parents yes, short-lived children no.
