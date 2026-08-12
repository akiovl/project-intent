#!/usr/bin/env python3
"""Safely scaffold a portable project-intent library without overwriting files."""

from __future__ import annotations

import argparse
import json
import posixpath
import sys
from pathlib import Path, PurePosixPath


def relative_path(value: str, label: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValueError(f"{label} must be a non-empty repository-relative path: {value}")
    return path


def write_new(path: Path, content: str) -> None:
    if path.exists() or path.is_symlink():
        raise FileExistsError(f"Refusing to overwrite existing path: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def inside(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def colliding_output_paths(targets: list[Path]) -> list[tuple[Path, Path]]:
    normalized = [path.resolve() for path in targets]
    collisions: list[tuple[Path, Path]] = []
    for index, left in enumerate(normalized):
        for right in normalized[index + 1 :]:
            if left == right or left in right.parents or right in left.parents:
                collisions.append((left, right))
    return collisions


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", required=True, help="Repository root")
    parser.add_argument("--intent-root", default="docs/project-intent")
    parser.add_argument("--checker-path", default="scripts/check-project-intent.py")
    parser.add_argument("--contract-root", default="domains")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).expanduser().resolve()
    if not repo_root.is_dir():
        print(f"Repository root is not a directory: {repo_root}", file=sys.stderr)
        return 2

    try:
        intent_rel = relative_path(args.intent_root, "--intent-root")
        checker_rel = relative_path(args.checker_path, "--checker-path")
        contract_rel = relative_path(args.contract_root, "--contract-root")
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2

    manifest_path = repo_root / ".project-intent.json"
    intent_root = repo_root.joinpath(*intent_rel.parts).resolve()
    checker_path = repo_root.joinpath(*checker_rel.parts).resolve()
    if not inside(intent_root, repo_root) or not inside(checker_path, repo_root):
        print("Selected paths must resolve inside the repository", file=sys.stderr)
        return 2
    if intent_root.exists() or intent_root.is_symlink():
        print(f"Refusing to merge into an existing intent root: {intent_root}", file=sys.stderr)
        return 1
    targets = [
        manifest_path,
        checker_path,
        intent_root / "README.md",
        intent_root / "coverage-map.md",
        intent_root / "relationship-map.md",
        intent_root / "foundation" / "README.md",
        intent_root / "foundation" / "project-promise.md",
        intent_root / "foundation" / "language-and-concepts.md",
        intent_root / "foundation" / "standing-decisions.md",
        intent_root.joinpath(*contract_rel.parts) / "README.md",
    ]
    collisions = colliding_output_paths(targets)
    if collisions:
        print("Selected output paths collide:", file=sys.stderr)
        for left, right in collisions:
            print(f"  {left} conflicts with {right}", file=sys.stderr)
        return 2
    conflicts = [str(path) for path in targets if path.exists() or path.is_symlink()]
    if conflicts:
        print("Refusing to overwrite existing paths:", file=sys.stderr)
        for path in conflicts:
            print(f"  {path}", file=sys.stderr)
        return 1

    manifest = {
        "schemaVersion": 1,
        "root": intent_rel.as_posix(),
        "entrypoint": "README.md",
        "coverage": "coverage-map.md",
        "relationships": "relationship-map.md",
        "standingDecisions": "foundation/standing-decisions.md",
        "contractRoots": [contract_rel.as_posix()],
        "requiredFiles": [
            "foundation/README.md",
            "foundation/project-promise.md",
            "foundation/language-and-concepts.md",
        ],
    }

    project_intent_link = posixpath.relpath("README.md", contract_rel.as_posix())
    coverage_link = posixpath.relpath("coverage-map.md", contract_rel.as_posix())
    relationships_link = posixpath.relpath("relationship-map.md", contract_rel.as_posix())

    files = {
        manifest_path: json.dumps(manifest, indent=2) + "\n",
        intent_root / "README.md": """# Project intent

> TODO: Replace every scaffold prompt before considering this library complete.

This is the plain-English twin of [PROJECT]: the quickest reliable way for a human or agent to understand what the project is, what people can do with it, how its meaningful parts connect, and what must remain true. It defines accepted meaning independently of implementation so readers can orient here before opening targeted source.

## Project at a glance

TODO: In one short paragraph, explain who this project serves, the problem it solves, the outcomes it promises, and the major capability areas. A cold-start reader should understand the project without scanning the repository.

## Start here

| If you need to understand or change… | Read… |
| --- | --- |
| Why the project exists, who it serves, or its boundaries | [Project promise](./foundation/project-promise.md) |
| The ordinary words used across the project | [Language and concepts](./foundation/language-and-concepts.md) |
| Rules that routine work must not accidentally undo | [Standing decisions](./foundation/standing-decisions.md) |
| Everything the project currently promises or makes possible | [Capability map](./coverage-map.md) |
| Parts whose behavior must be understood together | [Relationship map](./relationship-map.md) |
| One specific capability, experience, output, or workflow | [Behavior library](./DOMAINS_PATH/README.md) |

## How to use this before reading source

1. Read this page for the shared mental model.
2. Follow the smallest relevant link above.
3. Read linked related behavior only when the relationship map says it matters.
4. Open source, tests, schemas, or runbooks only for the mechanics and evidence needed by the task.

## Meaning and implementation

Project intent owns accepted meaning. Source code and technical documentation own implementation mechanics. If they disagree, TODO: state the project's precedence, conflict-resolution rule, and same-change maintenance rule.

Keep this entrypoint concise. Put detailed behavior in the linked pages instead of repeating it here.
""".replace("DOMAINS_PATH", contract_rel.as_posix()),
        intent_root / "coverage-map.md": """# Capability map

This is the skimmable map of everything the project currently promises, enables, publishes, or operates for a user or stakeholder. It is for fast orientation and routing, not implementation detail.

TODO: Directly link every current behavior leaf and explain the coverage boundary. Group links by plain-English capability area so a vibe coder or new agent can choose where to read next without knowing source layout.

## Current capabilities

- TODO: [Capability or experience](./DOMAINS_PATH/example.md) — one sentence describing who it is for and the outcome it provides.
""".replace("DOMAINS_PATH", contract_rel.as_posix()),
        intent_root / "relationship-map.md": """# Relationship map

TODO: Link behavior pages whose meanings, guarantees, or user journeys must be understood or changed together. Explain the relationship in one sentence. Keep this map small enough to route a reader without forcing them to load unrelated context.
""",
        intent_root / "foundation" / "README.md": """# Project foundation

- [Project promise](./project-promise.md)
- [Language and concepts](./language-and-concepts.md)
- [Standing decisions](./standing-decisions.md)

[Project intent](../README.md)
""",
        intent_root / "foundation" / "project-promise.md": """# Project promise

## In one sentence

TODO: State what the project does, for whom, and why it matters in ordinary language.

## Problem and outcome

TODO: Describe the problem people bring to this project and the outcome it promises.

## Who it serves

TODO: Describe the people or systems that rely on it and what each needs to understand.

## Scope and non-goals

TODO: State accepted boundaries and what the project deliberately does not promise.

[Project foundation](./README.md) · [Project intent](../README.md)
""",
        intent_root / "foundation" / "language-and-concepts.md": """# Language and concepts

TODO: Define the small shared vocabulary a non-technical owner, contributor, and agent should use to discuss the project consistently. Prefer ordinary language. Explain easily confused distinctions and words the project deliberately avoids.

[Project foundation](./README.md) · [Project intent](../README.md)
""",
        intent_root / "foundation" / "standing-decisions.md": """# Standing decisions

TODO: Record only protected rules that must not change incidentally. State that explicit owner direction is required to change them.

[Project foundation](./README.md) · [Project intent](../README.md)
""",
        intent_root.joinpath(*contract_rel.parts) / "README.md": """# Behavior library

This library explains the project's meaningful behavior in plain English. Organize it by the questions people ask and the reasons behavior changes, not by source directories, frameworks, services, or teams.

TODO: Replace this starter index with real capability areas. For each area, say what it covers and link its behavior pages. A reader should be able to move from a product idea to the right page without knowing the implementation.

[Project intent](PROJECT_INTENT_LINK) · [Capability map](COVERAGE_LINK) · [Relationship map](RELATIONSHIPS_LINK)
""".replace("PROJECT_INTENT_LINK", project_intent_link)
        .replace("COVERAGE_LINK", coverage_link)
        .replace("RELATIONSHIPS_LINK", relationships_link),
    }

    created: list[Path] = []
    try:
        for path, content in files.items():
            write_new(path, content)
            created.append(path)
        validator_source = Path(__file__).resolve().parent.parent / "assets" / "check_project_intent.py"
        if not validator_source.is_file():
            raise FileNotFoundError(f"Bundled validator is missing: {validator_source}")
        write_new(checker_path, validator_source.read_text(encoding="utf-8"))
        created.append(checker_path)
        checker_path.chmod(0o755)
    except Exception as error:
        for path in reversed(created):
            if path.is_file() or path.is_symlink():
                path.unlink()
        print(f"Scaffolding failed and created files were removed: {error}", file=sys.stderr)
        return 1

    print(f"Created project-intent scaffold at {intent_root}")
    print(f"Created manifest at {manifest_path}")
    print(f"Installed validator at {checker_path}")
    print("Replace all TODO and bracketed scaffold text, build the plain-English project model, tailor capability areas, then run the validator.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
