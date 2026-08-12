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

This library is the plain-language source of truth for [PROJECT]. It defines current accepted intent independently of implementation.

## Start here

1. [Project promise](./foundation/project-promise.md)
2. [Language and concepts](./foundation/language-and-concepts.md)
3. [Standing decisions](./foundation/standing-decisions.md)
4. [Coverage map](./coverage-map.md)
5. [Relationship map](./relationship-map.md)
6. [Domain contracts](./DOMAINS_PATH/README.md)

## Authority

TODO: State precedence, conflict handling, same-change maintenance, and what belongs outside this library.
""".replace("DOMAINS_PATH", contract_rel.as_posix()),
        intent_root / "coverage-map.md": """# Commitment coverage map

TODO: Directly link every current externally meaningful contract leaf and explain the coverage boundary.

## Current commitments

- TODO: [Name](./DOMAINS_PATH/example.md) — one-line meaning and audience.
""".replace("DOMAINS_PATH", contract_rel.as_posix()),
        intent_root / "relationship-map.md": """# Cross-domain relationship map

TODO: Link contracts that must be understood or changed together. Keep this intentionally small for a one-domain project.
""",
        intent_root / "foundation" / "README.md": """# Project foundation

- [Project promise](./project-promise.md)
- [Language and concepts](./language-and-concepts.md)
- [Standing decisions](./standing-decisions.md)

[Project intent](../README.md)
""",
        intent_root / "foundation" / "project-promise.md": """# Project promise

## Purpose

TODO: Describe why the project exists.

## Stakeholders and outcomes

TODO: Describe who relies on it and the outcomes it promises.

## Scope and non-goals

TODO: State accepted boundaries and what the project deliberately does not promise.

[Project foundation](./README.md) · [Project intent](../README.md)
""",
        intent_root / "foundation" / "language-and-concepts.md": """# Language and concepts

TODO: Define canonical stakeholder-facing terms, distinctions, and avoided ambiguous language.

[Project foundation](./README.md) · [Project intent](../README.md)
""",
        intent_root / "foundation" / "standing-decisions.md": """# Standing decisions

TODO: Record only protected rules that must not change incidentally. State that explicit owner direction is required to change them.

[Project foundation](./README.md) · [Project intent](../README.md)
""",
        intent_root.joinpath(*contract_rel.parts) / "README.md": """# Domain contracts

TODO: Replace this starter index with domains based on real reasons intent changes. Link every domain index and contract leaf.

[Project intent](PROJECT_INTENT_LINK) · [Coverage map](COVERAGE_LINK) · [Relationship map](RELATIONSHIPS_LINK)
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
    print("Replace all TODO and bracketed scaffold text, tailor domains, then run the validator.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
