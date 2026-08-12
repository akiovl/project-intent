---
name: create-project-intent
description: Create a durable, authoritative, plain-English semantic twin of a repository so vibe coders, non-technical owners, new contributors, and AI agents can understand what the project is and how it should behave without first rereading and remapping the whole codebase. Use only when the user explicitly asks to bootstrap, create, establish, or migrate a project-wide intent system, non-technical codebase, plain-English codebase, agent orientation layer, living product map, or source of truth for purpose, vocabulary, current capabilities, behavior contracts, relationships, standing decisions, and drift prevention. Inspect the repository once, compress durable meaning rather than implementation detail, create a concise linked intent library and manifest, add validation, and integrate maintenance guidance. Apply broadly to software and non-software repositories; do not impose an app-specific taxonomy. Do not invoke merely because ordinary project work lacks intent docs; maintain-project-intent handles that fast path.
---

# Create Project Intent

Create an owner-editable **plain-English twin of the codebase**: a compressed semantic model of what the project is, what people can rely on, how its meaningful parts relate, and what must remain true.

The source tree remains the authority for implementation mechanics. Project intent becomes the authority for accepted meaning. Its practical job is to pay the broad mapping cost once so future humans and agents can orient quickly, then inspect only the source relevant to their task.

Optimize for both audiences:

- A non-technical owner or vibe coder can read and change intended behavior without decoding implementation.
- A new agent can build a reliable high-level model from a small reading path before opening targeted code, tests, schemas, or operational files.

This is a one-time bootstrap. Do not create a second system when an authoritative equivalent already exists.

## Preserve authorization

Creating project intent changes repository documentation and usually its validation or contributor guidance. Do it only when the user explicitly requested creation or migration. Follow all repository rules for branches, commits, hooks, generated files, and documentation.

Do not commit, push, deploy, or rewrite unrelated documentation unless the user or repository instructions authorize it.

## 1. Preflight

1. Find the project root and read all applicable `AGENTS.md`, `CLAUDE.md`, contribution, documentation-maintenance, and repository-health instructions.
2. Check for `.project-intent.json` and declared authoritative systems such as `docs/project-intent/`, `project-intent/`, `docs/app-intent/`, a product-spec library, policy corpus, or equivalent.
3. If an equivalent already exists, do not scaffold a competitor. Use `maintain-project-intent` to assess or evolve it. Migrate names or layout only when the user explicitly requested migration.
4. Inspect working-tree status and preserve unrelated changes.
5. Identify existing validation entrypoints, documentation conventions, supported runtimes, and link checkers.

## 2. Pay the mapping cost once

Inspect the project rather than asking the owner to restate facts already present. Build the broad model during bootstrap so later tasks do not repeat the same archaeology. Sample the highest-signal sources:

- root and documentation indexes;
- current guides, policies, specifications, examples, schemas, and public interfaces;
- navigation, commands, endpoints, packages, workflows, pipelines, reports, datasets, or published outputs;
- tests that lock externally meaningful behavior;
- plans and issues for unresolved or future work;
- source structure only as evidence of current behavior, never automatic authority.

Record internally, then compress into plain English:

- purpose, stakeholders, desired outcomes, scope, and non-goals;
- canonical terms and easily confused concepts;
- rules that have regressed or must not change incidentally;
- every current externally meaningful commitment;
- coherent domains and contracts;
- cross-domain dependencies;
- contradictions, gaps, legacy claims, and proposals masquerading as current truth.

Do not turn the library into an inventory of source files. Extract durable meaning, navigation, boundaries, and relationships. Keep implementation evidence in technical documentation or source; add only the minimum pointers needed to help a reader locate relevant mechanics.

Read [evidence-and-conflicts.md](references/evidence-and-conflicts.md) before resolving conflicting sources.

## 3. Choose a semantic taxonomy

Organize by reasons intent changes, not by source-code directories, teams, frameworks, or deployment units.

Every system must provide these semantic roles, though project-specific filenames may refine them:

1. **Fast orientation:** a concise entrypoint that lets a new reader understand the project, choose a path, and stop reading unrelated material.
2. **Foundation:** project promise, stakeholders, outcomes, scope, non-goals, language, and boundaries.
3. **Standing decisions:** protected rules that require explicit owner direction to change.
4. **Capability map:** a complete, skimmable inventory of current externally meaningful capabilities, experiences, interfaces, outputs, and workflows. The manifest field remains `coverage` for compatibility.
5. **Behavior leaves:** what each coherent capability, experience, interface, deliverable, workflow, or operational behavior means in plain English.
6. **Relationship map:** complementary behavior pages that must be read or changed together.
7. **Maintenance and validation:** same-change synchronization and executable drift checks.

Read [taxonomy-patterns.md](references/taxonomy-patterns.md) to select domains appropriate to the project. Avoid empty symmetry: create only domains supported by real current commitments.

## 4. Resolve intent before writing

Use repository evidence to draft the clearest supported current meaning. Separate:

- accepted current intent;
- observed implementation behavior;
- unresolved work;
- future proposals;
- historical or removed behavior.

Do not silently declare one side of a material contradiction authoritative. If the evidence conflicts on project meaning and no existing authority resolves it, ask the owner a focused question before encoding that point. Continue with non-conflicting areas when practical.

Do not invent standing decisions merely because a pattern appears in code. Add one when repository guidance, repeated regression evidence, policy, tests plus documentation, or explicit owner direction establishes that the rule must resist incidental change.

## 5. Scaffold the portable core

The bundled scaffold requires Python 3 and uses only the standard library.

Use the bundled script after selecting the default root and script path:

```bash
python3 <skill-dir>/scripts/scaffold_project_intent.py --repo-root <repo-root>
```

Options:

```bash
--intent-root docs/project-intent
--checker-path scripts/check-project-intent.py
--contract-root domains
```

The script is deliberately non-destructive: it refuses to overwrite an existing manifest or target files. If repository conventions require different locations, pass explicit relative paths. Do not use `--force`; no such option exists.

The scaffold creates `.project-intent.json`, the semantic core, a starter domain index, and a self-contained Python validator. Rename or expand the domain folders after scaffolding when the evidence calls for a different taxonomy, then update the manifest.

If Python is unsuitable for the repository, port the validator to its supported runtime while preserving the checks and remove the Python copy.

## 6. Replace the scaffold with current truth

No placeholder may remain. Write direct, non-technical, present-tense intent.

### Optimize the entrypoint for a cold start

The entrypoint is the primary context-saving artifact. A new human or agent should be able to read it first, answer “what is this project?”, and choose the smallest next document set without scanning the repository.

Keep it concise and establish:

- a one-paragraph project model;
- who it serves and the outcomes it promises;
- the main capability areas in ordinary language;
- where to read next by task or question;
- what the library is and is not;
- its authority over implementation, tests, plans, issues, generated output, and older docs;
- what belongs in foundation, contracts, maps, and technical documentation;
- how contradictions are handled;
- the same-change update rule.

Do not front-load history, architecture inventories, exhaustive caveats, or implementation names. Link outward through progressive disclosure.

Each contract leaf should cover, where relevant:

1. why it exists and for whom;
2. how it is reached or triggered;
3. inputs, observable outputs, and meanings;
4. actions and when effects become committed;
5. normal, empty, partial, unavailable, permission, error, offline, restricted, and recovery behavior;
6. what must never happen; and
7. related contracts and guarantees.

Write for a smart reader who may not code. Lead with the mental model and observable meaning. Use short sections, concrete terms, and links to adjacent behavior. Avoid jargon when an ordinary phrase works. Do not duplicate source, schemas, API references, or test cases line by line.

The capability map must directly link every current behavior leaf. Do not list removed, legacy-only, speculative, or rejected commitments as current.

The relationship map must link contracts that cross domains or share guarantees. For a genuinely small one-domain project, explain why the map is intentionally minimal rather than manufacturing relationships.

## 7. Reconcile existing documentation

Review every current document that makes claims overlapping the new intent library:

- Port unique durable meaning into project intent.
- Update documents that should agree with it.
- Narrow technical documents to implementation details and link back to intent.
- Keep plans and issues explicitly future or unfinished.
- Remove redundant or stale authority claims only when permitted and after preserving unique meaning.
- Do not rewrite project intent to excuse current implementation.

Avoid creating an archive tree. Use version history for superseded text unless project rules require otherwise.

## 8. Install orientation and maintenance rules

Update the repository's canonical agent/contributor guidance to require `maintain-project-intent` for project work and state:

- project intent is authoritative for current meaning;
- new agents read the intent entrypoint first, then only the smallest relevant intent pages before targeted source inspection;
- broad source remapping is unnecessary when intent already answers the high-level question, but implementation must still be inspected when mechanics or verification matter;
- relevant intent must be read before changing behavior or policy;
- affected intent and secondary docs change in the same commit/change;
- new or removed commitments update coverage and relationships;
- conflicts between authoritative intent documents go to the owner;
- meaning-neutral refactors review intent but need not edit it.

Add the validator to the repository's existing fast health command, test suite, or pre-commit workflow when one exists. Do not replace broader checks. If no automation framework exists, document the direct checker command in the repository's active development instructions.

## 9. Validate and audit

Run:

```bash
python3 <checker-path> --repo-root <repo-root>
```

Then run the repository's link checker, documentation tests, and health gates. The bundled validator checks:

- manifest safety and required targets;
- required files and contract roots;
- broken relative Markdown links;
- reachability of every intent document from the entrypoint;
- direct capability-map links to every behavior leaf;
- unresolved scaffold placeholders;
- machine-absolute local links.

Finally audit semantic quality manually:

- Can a cold-start reader explain the project and its major capability areas after reading only the entrypoint?
- Can a vibe coder express a behavior change using the library's vocabulary without understanding source layout?
- Can an agent choose the smallest relevant intent and source-reading path instead of remapping the repository?
- Does every page earn its context cost, or is it repeating source and other intent pages?
- Does coverage match every current external commitment?
- Are behavior pages grouped by meaning rather than architecture?
- Are standing decisions truly protected rules?
- Are current intent, observed behavior, future work, and history separated?
- Can a new contributor find all behavior pages affected by a change?
- Did any competing source of product/project truth remain?

In the final response, summarize the taxonomy, authority model, conflicts resolved or left for the owner, validation integration, and commands run.
