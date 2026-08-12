from __future__ import annotations

import json
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SCAFFOLD = (
    REPOSITORY_ROOT
    / "plugins"
    / "project-intent"
    / "skills"
    / "create-project-intent"
    / "scripts"
    / "scaffold_project_intent.py"
)


class ScaffoldProjectIntentTests(unittest.TestCase):
    def run_scaffold(self, repository: Path, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(SCAFFOLD),
                "--repo-root",
                str(repository),
                *arguments,
            ],
            check=False,
            capture_output=True,
            text=True,
        )

    def assert_collision_is_rejected(self, *arguments: str) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repository = Path(temporary_directory)
            result = self.run_scaffold(repository, *arguments)

            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn("Selected output paths collide", result.stderr)
            self.assertEqual(list(repository.iterdir()), [])

    def test_creates_the_default_scaffold_and_executable_checker(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repository = Path(temporary_directory)
            result = self.run_scaffold(repository)

            self.assertEqual(result.returncode, 0, result.stderr)
            manifest = json.loads((repository / ".project-intent.json").read_text())
            self.assertEqual(manifest["contractRoots"], ["domains"])

            entrypoint = (repository / "docs" / "project-intent" / "README.md").read_text()
            coverage = (repository / "docs" / "project-intent" / "coverage-map.md").read_text()
            behavior_index = (
                repository / "docs" / "project-intent" / "domains" / "README.md"
            ).read_text()
            self.assertIn("plain-English twin", entrypoint)
            self.assertIn("How to use this before reading source", entrypoint)
            self.assertIn("# Capability map", coverage)
            self.assertIn("# Behavior library", behavior_index)

            checker = repository / "scripts" / "check-project-intent.py"
            self.assertTrue(checker.is_file())
            self.assertTrue(checker.stat().st_mode & stat.S_IXUSR)

    def test_rejects_checker_collision_with_manifest(self) -> None:
        self.assert_collision_is_rejected("--checker-path", ".project-intent.json")

    def test_rejects_duplicate_contract_index(self) -> None:
        self.assert_collision_is_rejected("--contract-root", "foundation")

    def test_rejects_manifest_as_an_intent_root_ancestor(self) -> None:
        self.assert_collision_is_rejected(
            "--intent-root",
            ".project-intent.json/intent",
        )


if __name__ == "__main__":
    unittest.main()
