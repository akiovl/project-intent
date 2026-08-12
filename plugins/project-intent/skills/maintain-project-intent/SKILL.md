---
name: maintain-project-intent
description: >-
  Maintain and use a project's authoritative plain-English semantic twin during repository work. Use implicitly for substantive project requests: questions, investigations, plans, reviews, fixes, features, refactors, documentation, tests, releases, operations, and deletions. Start with the intent entrypoint for the high-level model, route to the smallest relevant behavior pages, and avoid remapping unrelated source; then inspect targeted implementation whenever mechanics, debugging, security, or verification require it. Preserve standing decisions, compare artifacts against accepted meaning, and update affected intent in the same change when externally meaningful behavior changes. Use alongside domain-specific skills. Also use for cold-start orientation, vibe-coder collaboration, audits, reconciliation, coverage checks, and drift prevention. If no intent system exists, take the fast path under repository guidance; use create-project-intent only when the user explicitly asks to bootstrap one.
---

# Maintain Project Intent

Treat project intent as the project's **plain-English codebase**: a compact semantic twin that answers what the project means and what must remain true, independent of its current implementation or file layout.

Use it as an orientation and routing layer. It should reduce repeated broad codebase archaeology, not replace the source evidence needed for the task.

## Apply the right level of work

Use this skill as a lightweight guardrail on every project request, not as a reason to turn every task into a documentation project.

1. Discover whether authoritative intent exists.
2. Read the entrypoint to establish the project model and vocabulary.
3. Follow its maps to the smallest relevant intent pages.
4. Inspect only the implementation needed to execute or verify the request.
5. Perform the requested work under the user's existing authorization.
6. Update intent only when intended externally meaningful behavior, policy, vocabulary, outcomes, or guarantees change.
7. Validate in proportion to the change.

For discovery details and legacy layouts, read [discovery-and-routing.md](references/discovery-and-routing.md) only when the location or authority is unclear.

## Discover authority

From the project root, use this order:

1. Read applicable repository instructions such as `AGENTS.md`, `CLAUDE.md`, and nested equivalents.
2. Look for `.project-intent.json` and follow its `root` and `entrypoint`.
3. Otherwise inspect declared sources of truth and common locations such as `docs/project-intent/`, `project-intent/`, or `docs/app-intent/`.
4. If no intent library exists, continue the task using normal repository guidance. Do not create one implicitly or repeatedly suggest it.
5. If multiple candidates claim authority and repository guidance does not resolve them, stop before making a meaning-changing decision and ask the owner.

Do not confuse an implementation plan, backlog, generated reference, architecture document, or historical report with current project intent unless the project explicitly grants it that authority.

## Route the request

Always read the intent entrypoint. Treat it as the cold-start briefing, not a checklist to read the whole library. Then select the smallest relevant set:

- Purpose, vocabulary, scope, stakeholder, or policy changes: read the foundation and standing decisions.
- A particular capability, experience, interface, workflow, deliverable, or operational behavior: use the capability map to find its behavior leaf.
- Work crossing multiple areas: read the relationship map and every linked behavior page.
- Removal, rename, split, or merge: inspect capability-map entries, relationships, terminology, and dependent behavior pages.
- Review or diagnosis: compare the observed artifact against intent without rewriting intent to excuse the artifact.

After routing, inspect source narrowly:

- Read code, tests, schemas, logs, or runbooks when the request depends on implementation mechanics, actual behavior, security, performance, or proof.
- Do not recursively map unrelated modules merely to feel oriented when the intent entrypoint and maps already supply that context.
- If intent lacks enough detail to choose a source-reading path, report the coverage gap and use targeted repository evidence to proceed.

Read applicable standing decisions before proposing or making changes. A standing decision may change only when the owner clearly changes that decision, not merely because a refactor, redesign, migration, cleanup, or consistency pass would be easier.

## Determine the kind of task

### Explain, inspect, or diagnose

- Treat the request as read-only unless the user also asks for changes.
- Explain intended behavior from project intent and observed behavior from artifacts as distinct facts.
- Report contradictions; do not silently choose the implementation over intent.
- If two authoritative intent documents conflict, ask the owner rather than using code, tests, popularity, or personal preference as the deciding vote.

### Plan, design, or review

- Use intent as acceptance criteria and as a constraint on proposed work.
- Identify every affected contract, coverage entry, standing decision, and related durable document.
- Flag proposals that create competing sources of truth, undocumented surfaces or outputs, hidden destructive effects, or weakened guarantees.
- Do not edit files when the user asked only for a plan, review, or diagnosis.

### Implement or edit

Classify the change before editing:

- **Meaning-neutral:** Internal refactors, formatting, test restructuring, or implementation replacement that leaves intent fully accurate. Review relevant intent and leave it unchanged.
- **Meaning-preserving correction:** Implementation or secondary docs disagree with intent. Move them toward intent; do not rewrite intent to legitimize the mismatch.
- **Meaning-changing:** The user's requested outcome changes externally meaningful behavior, policy, vocabulary, scope, outputs, interfaces, recovery, or guarantees. Update every affected intent document in the same change.
- **Decision-changing:** The work changes a protected standing decision. Require clear owner authorization for that decision and update its standing-decision entry plus all dependent contracts.

Use [change-impact-matrix.md](references/change-impact-matrix.md) when the blast radius is not obvious.

## Keep the library coherent

For a meaning-changing edit:

1. Update the most specific behavior leaves.
2. Update purpose, language, boundaries, or standing decisions when affected.
3. Add, rename, merge, or remove the matching capability-map entry.
4. Update cross-area relationships and complementary behavior pages.
5. Review all competing durable documentation outside the intent library. Update it, narrow it to technical or historical context, or remove it after preserving unique durable meaning.
6. Keep plans and issues about future or unfinished work; do not let them redefine current intent.
7. Keep implementation names, database schemas, providers, framework details, and transient rollout mechanics out of intent unless they are themselves an externally binding promise.

When adding a new behavior leaf, describe:

1. why it exists and for whom;
2. how it is reached or what triggers it;
3. inputs, observable outputs, and meanings;
4. actions and when effects become committed;
5. loading, empty, partial, failure, offline, permission, restricted, and recovery states where relevant;
6. what must never happen; and
7. related contracts and guarantees.

Use direct, non-technical language. State current accepted intent only. Keep proposals, uncertainty, legacy behavior, and rejected experiments elsewhere.

Preserve the context advantage:

- Keep the entrypoint and maps concise and highly linked.
- Put a fact in the smallest authoritative page and link to it rather than duplicating it.
- Summarize observable meaning; do not mirror implementation, schemas, tests, or filenames into prose.
- Split a page when unrelated readers repeatedly have to load irrelevant sections.
- Merge or trim pages that add navigation cost without a distinct reason to change.

## Respect scope and source control

- This skill does not expand the user's authorization. Follow read-only versus write requests exactly.
- Use other applicable skills for the domain work; this skill supplies the intent guardrail.
- Preserve unrelated working-tree changes.
- Follow project-specific rules for branches, commits, hooks, generated files, and deployment.
- Do not commit or push solely because this skill ran unless the user or repository requires it.

## Validate

Run the project's intent checker when present, then its normal narrow and broad health gates as appropriate. At minimum verify:

- a cold-start reader can understand the project and route a task from the entrypoint without scanning the repository;
- the entrypoint and indexes link to every current intent document;
- the capability map contains every current externally meaningful surface, interface, output, or workflow;
- removed and renamed concepts do not survive in current documentation;
- linked complementary behavior pages agree;
- no placeholder or unresolved proposal is presented as accepted intent;
- all affected secondary docs agree with the authoritative library.

In the final response, state whether intent changed, which intent contracts were affected, and what validation ran. For a meaning-neutral task, a short statement that relevant intent remains accurate is enough.
