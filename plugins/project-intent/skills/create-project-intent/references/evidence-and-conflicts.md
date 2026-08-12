# Evidence and conflicts

Use this reference while inventorying an existing project and resolving competing claims.

## Evidence priority

Follow explicit repository authority when it exists. Otherwise use this default order as a diagnostic aid, not permission to invent intent:

1. explicit owner direction for the current bootstrap;
2. durable policy, accepted specification, or repository governance that clearly claims authority;
3. current stakeholder-facing documentation and public contracts;
4. tests that encode externally meaningful guarantees;
5. implementation and generated output as evidence of behavior;
6. active plans and issues as evidence of unresolved or future work;
7. history and removed artifacts as evidence of former behavior only.

A lower source can reveal a contradiction but cannot silently overrule a higher one.

## Classify each claim

Assign each material claim to exactly one state:

- **Accepted current intent:** belongs in project intent.
- **Observed current behavior:** may disagree with intent; belongs in findings or implementation docs.
- **Unresolved:** belongs in an issue, decision log, or owner question.
- **Proposed future intent:** belongs in a plan or proposal.
- **Historical or removed:** belongs in version history or clearly historical documentation.

Do not merge these states into prose such as “currently X, but eventually Y” inside the authoritative current contract.

## Ask only material questions

Ask the owner when competing plausible answers would materially change:

- project purpose, audience, or scope;
- a stakeholder-visible result or commitment;
- access, privacy, safety, trust, retention, or destructive behavior;
- a standing decision;
- whether a capability is current versus proposed or removed;
- which of two documents is authoritative.

Do not ask about facts discoverable from repository instructions, links, schemas, tests, or current public interfaces.

## Avoid implementation capture

Rewrite technical evidence into meaning:

- “Class `FooScheduler` calls queue `bar_v2`” is architecture.
- “Accepted work is delivered once, remains traceable, and can be retried without duplicate effects” is intent.

Retain a provider, protocol, file format, command name, or technical constraint only when it is itself part of the project's externally binding contract.

## Compress for the next reader

The bootstrap is where the repository-wide mapping cost is paid. Preserve its durable conclusions, not the investigation transcript.

- State the smallest mental model that lets a cold-start reader navigate correctly.
- Prefer one authoritative explanation plus links over repeated summaries.
- Record what a capability means, not every file that participates in it.
- Add a source pointer only when it materially helps a future reader find mechanics; do not maintain a second architecture inventory inside intent.
- Keep uncertainty and unresolved contradictions outside accepted intent so future agents do not spend context separating current truth from proposals.

## Identify standing decisions

A rule belongs in standing decisions when at least one is true:

- the owner explicitly protects it;
- repository instructions say it must not change incidentally;
- it has regressed repeatedly and the accepted behavior is clear;
- policy, compatibility, safety, or trust requires it;
- many contracts depend on it and ordinary consistency work could erase it.

Standing decisions are not a list of every design choice. Keep routine behavior in its specific contract.
