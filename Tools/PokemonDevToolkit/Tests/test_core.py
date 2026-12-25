"""Automated tests for PokemonDevToolkit core."""

import json
import subprocess
import sys
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

from Core import __version__
from Core.config import (
    TOOLKIT_ROOT,
    PROJECT_ROOT,
    load_config,
    resolve_project_file,
    resolve_blender,
    resolve_unreal,
)
from Core.runner import run_command
from Core.diagnostics import run_diagnostics


class TestConfiguration(unittest.TestCase):

    def test_toolkit_version(self):
        self.assertEqual(__version__, "0.1.0")

    def test_toolkit_root(self):
        self.assertEqual(
            TOOLKIT_ROOT.name,
            "PokemonDevToolkit",
        )

    def test_project_root(self):
        self.assertEqual(
            TOOLKIT_ROOT,
            PROJECT_ROOT / "Tools" / "PokemonDevToolkit",
        )

    def test_valid_configuration(self):
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory)
            config_file = config_dir / "settings.local.json"

            config_file.write_text(
                json.dumps({"schema_version": 1}),
                encoding="utf-8",
            )

            with patch("Core.config.CONFIG_DIR", config_dir):
                self.assertEqual(
                    load_config()["schema_version"], 1
                )

    def test_missing_configuration(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch(
                "Core.config.CONFIG_DIR", Path(directory)
            ):
                with self.assertRaises(FileNotFoundError):
                    load_config()

    def test_invalid_schema(self):
        with tempfile.TemporaryDirectory() as directory:
            config_dir = Path(directory)
            config_file = config_dir / "settings.local.json"

            config_file.write_text(
                json.dumps({"schema_version": 999}),
                encoding="utf-8",
            )

            with patch("Core.config.CONFIG_DIR", config_dir):
                with self.assertRaises(ValueError):
                    load_config()

    def test_project_path(self):
        config = {"project_file": "Game/Game.uproject"}

        self.assertEqual(
            resolve_project_file(config),
            PROJECT_ROOT / "Game" / "Game.uproject",
        )

    def test_blender_path(self):
        config = {
            "blender": {
                "executable": "Blender/blender.exe"
            }
        }

        self.assertEqual(
            resolve_blender(config),
            Path("Blender/blender.exe"),
        )

    def test_unreal_path(self):
        config = {
            "unreal": {
                "engine_root": "Unreal"
            }
        }

        self.assertEqual(
            resolve_unreal(config),
            Path("Unreal")
            / "Engine"
            / "Binaries"
            / "Win64"
            / "UnrealEditor.exe",
        )


class TestRunner(unittest.TestCase):

    def test_successful_command(self):
        result = run_command([
            sys.executable,
            "-c",
            "print('TOOLKIT_TEST_SUCCESS')",
        ])

        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "TOOLKIT_TEST_SUCCESS", result.stdout
        )

    def test_failed_command(self):
        result = run_command([
            sys.executable,
            "-c",
            "raise SystemExit(7)",
        ])

        self.assertEqual(result.returncode, 7)

    def test_command_timeout(self):
        with self.assertRaises(subprocess.TimeoutExpired):
            run_command([
                sys.executable,
                "-c",
                "import time; time.sleep(10)",
            ], timeout=1)

    def test_missing_executable(self):
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "missing.exe"

            with self.assertRaises(FileNotFoundError):
                run_command([missing])


class TestDiagnostics(unittest.TestCase):

    def test_missing_installations(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            config = {
                "project_file": str(root / "Missing.uproject"),
                "python": {
                    "expected_version": "0.0.0"
                },
                "blender": {
                    "executable": str(root / "blender.exe"),
                    "expected_version": "5.3.1",
                },
                "unreal": {
                    "engine_root": str(root / "Unreal"),
                    "expected_version": "5.9",
                },
            }

            results = run_diagnostics(config)
            checks = {
                item["name"]: item["success"]
                for item in results
            }

            self.assertFalse(checks["Python"])
            self.assertFalse(checks["Project file"])
            self.assertFalse(checks["Blender executable"])
            self.assertFalse(checks["Unreal executable"])
            self.assertFalse(checks["Unreal version"])


if __name__ == "__main__":
    unittest.main()
