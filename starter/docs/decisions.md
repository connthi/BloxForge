# Architecture Decision Log

> Append only. Never rewrite history. The point of this file is that decisions
> stop being re-litigated every session.

Format:

## YYYY-MM-DD — [Decision title]
**Context:** what problem prompted this
**Decision:** what we chose
**Alternatives considered:** what we didn't choose and why
**Consequences:** what this makes easy, what it makes hard

---

## 2026-XX-XX — Use ProfileStore for all persistence
**Context:** Needed a data layer that survives session conflicts and server
crashes without duplicating or losing player data.
**Decision:** ProfileStore, wrapped in a single DataService. Nothing else in the
codebase touches DataStoreService.
**Alternatives considered:** raw DataStoreService (rejected: session locking and
retry logic are genuinely hard to get right); DataStore2 (rejected: less
actively maintained than ProfileStore).
**Consequences:** One dependency to document for buyers. Single choke point for
all data, which makes the module extractable and sellable.
