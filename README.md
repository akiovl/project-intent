# Project Intent: a plain-English codebase for humans and AI

Vibe coding gets harder when every new collaborator or agent has to rediscover the whole repository before making a useful change. Project Intent creates a compact, owner-editable, non-technical twin of the codebase: a linked set of plain-English pages that explains what the project is, how its parts behave, how they connect, and what must not regress.

Think of it as the semantic layer above the source:

- **Source code explains how the project is implemented.**
- **Project intent explains what the project means and what must remain true.**

This gives vibe coders a way to steer the project without translating every idea into technical language first. It gives new agents a high-signal orientation layer so they can read the entrypoint, map, and relevant behavior pages before opening only the source they actually need. That reduces repeated codebase archaeology and context spent rebuilding the same high-level model.

It does not replace source code, tests, or technical documentation. Agents still inspect implementation when they need mechanics, debugging evidence, security details, or verification. The plain-English codebase is the first stop for meaning, not the only source needed for engineering.

The plugin contains two skills:

- `create-project-intent` pays the mapping cost once by bootstrapping the plain-English codebase when explicitly requested.
- `maintain-project-intent` keeps that semantic twin accurate during everyday work and uses it to orient before broad source inspection.

## Who it helps

| Reader | What they get |
| --- | --- |
| Vibe coder or non-technical owner | A place to describe, review, and change behavior in ordinary language without needing to understand the implementation first. |
| New coding agent | A compact map of purpose, vocabulary, current capabilities, protected decisions, and cross-feature relationships before targeted code reading. |
| Existing contributor | Shared acceptance criteria that survive refactors, framework changes, and agent handoffs. |

## Install

Add this repository as a Codex plugin marketplace, then install the plugin:

```bash
codex plugin marketplace add akiovl/project-intent
codex plugin add project-intent@project-intent
```

Restart Codex after installation so the new skills are discovered.

## Use

Create the plain-English twin for a repository:

```text
Use $create-project-intent to build a concise plain-English twin of this codebase for humans and future agents.
```

The maintenance skill is designed to activate automatically for substantive repository work. You can also invoke it directly:

```text
Use $maintain-project-intent to orient from the plain-English codebase, then make this change without letting it drift.
```

## What the bootstrap creates

The bootstrap skill inspects the repository once, compresses the durable meaning into a semantic map, and creates:

- a short entrypoint for fast orientation;
- a foundation for purpose, audience, shared language, boundaries, and protected decisions;
- a complete map of current user- or stakeholder-meaningful capabilities;
- focused behavior pages organized by why something changes, not by source folders;
- a relationship map showing which parts must be understood together;
- maintenance guidance and a drift checker so the plain-English twin stays useful.

It also creates a `.project-intent.json` manifest so future agents can discover the entrypoint deterministically. The scaffold refuses to overwrite an existing intent system.

The generated checker and scaffold use Python 3 and only the standard library.

## Repository layout

```text
.agents/plugins/marketplace.json
plugins/project-intent/
├── .codex-plugin/plugin.json
└── skills/
    ├── create-project-intent/
    └── maintain-project-intent/
```

## Updating

Refresh the marketplace snapshot and reinstall the plugin:

```bash
codex plugin marketplace upgrade project-intent
codex plugin remove project-intent@project-intent
codex plugin add project-intent@project-intent
```

## Development validation

Run the scaffold regression tests:

```bash
python3 -m unittest discover -s tests -v
```

Then validate the plugin with Codex's bundled plugin-creator validator:

```bash
uv run --with pyyaml python \
  "$HOME/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py" \
  plugins/project-intent
```

The skill folders can be validated individually with `quick_validate.py` from Codex's bundled `skill-creator` skill.

## License

MIT
