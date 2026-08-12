#!/usr/bin/env python3
"""Validate a repository's .project-intent.json and intent Markdown graph."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
PLACEHOLDER_RE = re.compile(
    r"(?i:\b(?:TODO|TBD|FIXME)\b)|\[(?:PROJECT|NAME|REPLACE|DESCRIBE|LIST)(?:[ _-][A-Z0-9 _-]*)?\]",
)
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def safe_relative(value: object, label: str, errors: list[str]) -> PurePosixPath | None:
    if not isinstance(value, str) or not value.strip():
        errors.append(f"{label} must be a non-empty relative path")
        return None
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts:
        errors.append(f"{label} must stay inside the repository: {value}")
        return None
    return path


def strip_fenced_blocks(text: str) -> str:
    result: list[str] = []
    in_fence = False
    marker = ""
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match:
            token = match.group(1)
            if not in_fence:
                in_fence = True
                marker = token[0]
            elif token[0] == marker:
                in_fence = False
            continue
        if not in_fence:
            result.append(line)
    return "\n".join(result)


def link_target(raw: str) -> str:
    value = raw.strip()
    if value.startswith("<") and ">" in value:
        value = value[1 : value.index(">")]
    elif " " in value:
        value = value.split(" ", 1)[0]
    return unquote(value.split("#", 1)[0])


def inside(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", default=None)
    args = parser.parse_args()

    start = Path(args.repo_root).expanduser().resolve() if args.repo_root else Path.cwd().resolve()
    repo_root = start
    while not (repo_root / ".project-intent.json").is_file() and repo_root != repo_root.parent:
        repo_root = repo_root.parent
    manifest_path = repo_root / ".project-intent.json"
    if not manifest_path.is_file():
        print("No .project-intent.json found at or above the selected path", file=sys.stderr)
        return 1

    errors: list[str] = []
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Cannot read {manifest_path}: {error}", file=sys.stderr)
        return 1
    if not isinstance(manifest, dict):
        print(".project-intent.json must contain an object", file=sys.stderr)
        return 1
    if manifest.get("schemaVersion") != 1:
        errors.append("schemaVersion must be 1")

    root_rel = safe_relative(manifest.get("root"), "root", errors)
    if root_rel is None:
        return report(errors)
    intent_root = repo_root.joinpath(*root_rel.parts).resolve()
    if not inside(intent_root, repo_root) or not intent_root.is_dir():
        errors.append(f"Intent root does not exist inside the repository: {intent_root}")
        return report(errors)

    path_fields = ["entrypoint", "coverage", "standingDecisions"]
    if "relationships" in manifest:
        path_fields.append("relationships")
    resolved_fields: dict[str, Path] = {}
    for field in path_fields:
        rel = safe_relative(manifest.get(field), field, errors)
        if rel is not None:
            target = intent_root.joinpath(*rel.parts).resolve()
            if not inside(target, intent_root):
                errors.append(f"{field} escapes the intent root: {rel}")
            elif not target.is_file():
                errors.append(f"Missing {field}: {target.relative_to(repo_root)}")
            else:
                resolved_fields[field] = target

    required = manifest.get("requiredFiles", [])
    if not isinstance(required, list):
        errors.append("requiredFiles must be an array")
        required = []
    for index, value in enumerate(required):
        rel = safe_relative(value, f"requiredFiles[{index}]", errors)
        if rel is not None:
            target = intent_root.joinpath(*rel.parts).resolve()
            if not inside(target, intent_root) or not target.is_file():
                errors.append(f"Missing required file: {value}")

    contract_values = manifest.get("contractRoots")
    if not isinstance(contract_values, list) or not contract_values:
        errors.append("contractRoots must be a non-empty array")
        contract_values = []
    contract_roots: list[Path] = []
    for index, value in enumerate(contract_values):
        rel = safe_relative(value, f"contractRoots[{index}]", errors)
        if rel is not None:
            target = intent_root.joinpath(*rel.parts).resolve()
            if not inside(target, intent_root) or not target.is_dir():
                errors.append(f"Missing contract root: {value}")
            else:
                contract_roots.append(target)

    markdown_files = sorted(intent_root.rglob("*.md"))
    for upper in intent_root.rglob("*.MD"):
        errors.append(f"Markdown extension must be lowercase: {upper.relative_to(repo_root)}")

    graph: dict[Path, set[Path]] = {}
    for path in markdown_files:
        resolved_path = path.resolve()
        if not inside(resolved_path, intent_root):
            errors.append(f"Intent document resolves outside the intent root: {path.relative_to(repo_root)}")
            continue
        graph[resolved_path] = set()
        text = path.read_text(encoding="utf-8")
        prose = strip_fenced_blocks(text)
        if PLACEHOLDER_RE.search(prose):
            errors.append(f"Unresolved scaffold placeholder: {path.relative_to(repo_root)}")
        for raw in LINK_RE.findall(prose):
            target_text = link_target(raw)
            if not target_text:
                continue
            lowered = target_text.lower()
            if lowered.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            if target_text.startswith("/") or re.match(r"^[A-Za-z]:[\\/]", target_text):
                errors.append(f"Machine-absolute link in {path.relative_to(repo_root)}: {target_text}")
                continue
            target = (path.parent / target_text).resolve()
            if not inside(target, repo_root):
                errors.append(f"Link escapes repository in {path.relative_to(repo_root)}: {target_text}")
                continue
            if not target.exists():
                errors.append(f"Broken link in {path.relative_to(repo_root)}: {target_text}")
                continue
            if target.is_dir():
                target = target / "README.md"
                if not target.is_file():
                    errors.append(f"Directory link has no README.md in {path.relative_to(repo_root)}: {target_text}")
                    continue
            if target.suffix.lower() == ".md" and inside(target, intent_root) and target.is_file():
                graph[resolved_path].add(target.resolve())

    entrypoint = resolved_fields.get("entrypoint")
    if entrypoint is not None:
        reached: set[Path] = set()
        pending = [entrypoint.resolve()]
        while pending:
            current = pending.pop()
            if current in reached:
                continue
            reached.add(current)
            pending.extend(graph.get(current, set()) - reached)
        for path in markdown_files:
            if path.resolve() not in reached:
                errors.append(f"Intent document is unreachable from entrypoint: {path.relative_to(repo_root)}")

    coverage = resolved_fields.get("coverage")
    if coverage is not None:
        direct = graph.get(coverage.resolve(), set())
        for contract_root in contract_roots:
            for path in sorted(contract_root.rglob("*.md")):
                if path.name.lower() == "readme.md":
                    continue
                if path.resolve() not in direct:
                    errors.append(f"Capability map must directly link behavior leaf: {path.relative_to(repo_root)}")

    return report(errors, len(markdown_files))


def report(errors: list[str], document_count: int = 0) -> int:
    if errors:
        print(f"Project-intent validation failed with {len(errors)} issue(s):", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"Project-intent validation passed ({document_count} Markdown documents).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
