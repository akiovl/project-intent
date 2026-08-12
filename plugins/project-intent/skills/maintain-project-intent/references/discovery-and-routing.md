# Discovery and routing

Use this reference only when the project-intent location, authority, or routing is unclear.

## Preferred manifest

The portable root marker is `.project-intent.json`:

```json
{
  "schemaVersion": 1,
  "root": "docs/project-intent",
  "entrypoint": "README.md",
  "coverage": "coverage-map.md",
  "relationships": "relationship-map.md",
  "standingDecisions": "foundation/standing-decisions.md",
  "contractRoots": ["domains"],
  "requiredFiles": []
}
```

Paths after `root` are relative to the intent root. `relationships` may be omitted for a very small project with no meaningful cross-area contracts. `requiredFiles` may list project-specific indexes or foundations.

Reject absolute paths and paths escaping the repository. If the manifest is malformed, report it and use explicit repository guidance only; do not guess silently.

## Discovery commands

Prefer focused searches:

```bash
rg --files -g '.project-intent.json' -g 'AGENTS.md' -g 'CLAUDE.md' -g 'README.md'
find docs project-intent -maxdepth 3 -type f 2>/dev/null | sort
rg -n "source of truth|authoritative|project intent|product intent|standing decisions" AGENTS.md CLAUDE.md README.md docs 2>/dev/null
```

Avoid scanning dependency, generated, cache, or version-control directories.
When a listed command is unavailable, use the platform's equivalent file and
text search rather than treating that tool as a requirement.

## Authority hierarchy

Use the project's declared hierarchy. In the absence of a more specific declaration, prefer:

1. explicit owner direction in the current request;
2. authoritative project-intent documents;
3. repository governance and durable policy documents;
4. accepted contracts and tests as evidence;
5. implementation and generated output as observed behavior;
6. plans, issues, notes, and history as non-current context.

Explicit owner direction may change ordinary intent as part of the requested work. A protected standing decision still requires clear direction aimed at that decision.

## Routing without fixed taxonomy

Do not assume directories named `frontend` and `backend`. Locate semantic roles:

- **Foundation:** purpose, outcomes, stakeholders, vocabulary, boundaries, non-goals.
- **Standing decisions:** protected rules that must not regress incidentally.
- **Capability map (manifest field `coverage`):** inventory of every current externally meaningful surface, interface, output, workflow, or operational entry point.
- **Contract leaves:** the specific intended behavior for one coherent capability or experience.
- **Relationships:** links between contracts that must change or be read together.
- **Maintenance:** repository rules and automated checks keeping the library authoritative.

The project's names may differ. Follow the entrypoint and maps rather than guessing from folder names.

## Context-efficient orientation

Use the intent library to avoid rebuilding the same whole-repository model on every task:

1. Read the entrypoint for purpose, audience, vocabulary, and major capability areas.
2. Use the capability map to select the relevant behavior leaf.
3. Use relationships only when the task crosses a documented boundary.
4. Inspect targeted source and tests for mechanics and proof.

Do not treat token reduction as permission to skip necessary evidence. The savings should come from avoiding unrelated discovery and duplicated explanations, not from guessing about implementation.

## Missing system fast path

If no authoritative intent system exists:

- continue the user's actual request under repository guidance;
- do not create files or broaden scope;
- do not claim implementation is authoritative unless repository guidance says so;
- mention `create-project-intent` only when the user asks about intent, specifications, documentation governance, or preventing drift.
