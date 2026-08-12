# Project Intent for Codex

Two portable Codex skills for keeping a repository's intended meaning separate from its current implementation:

- `create-project-intent` bootstraps an authoritative, implementation-independent intent library when explicitly requested.
- `maintain-project-intent` keeps everyday project work aligned with an existing intent library and takes a lightweight fast path when none exists.

## Install

Add this repository as a Codex plugin marketplace, then install the plugin:

```bash
codex plugin marketplace add akiovl/project-intent
codex plugin add project-intent@project-intent
```

Restart Codex after installation so the new skills are discovered.

## Use

Bootstrap intent for a repository:

```text
Use $create-project-intent to create an authoritative project-intent system for this repository.
```

The maintenance skill is designed to activate automatically for substantive repository work. You can also invoke it directly:

```text
Use $maintain-project-intent to review this change against the repository's authoritative intent.
```

## What the bootstrap creates

The bootstrap skill inspects the repository, derives a semantic taxonomy, creates a `.project-intent.json` manifest and linked intent library, installs a drift checker, and integrates maintenance rules with existing repository guidance. It refuses to overwrite an existing intent system.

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
