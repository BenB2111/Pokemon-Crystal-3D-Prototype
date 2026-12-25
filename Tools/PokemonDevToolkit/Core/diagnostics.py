"""Development environment diagnostics."""

import json
import platform

from Core.config import (
    resolve_project_file,
    resolve_blender,
    resolve_unreal,
)
from Core.runner import run_command


def run_diagnostics(config):
    results = []

    def add(name, success, details):
        results.append({
            "name": name,
            "success": bool(success),
            "details": str(details),
        })

    # External Python
    python_version = platform.python_version()
    add(
        "Python",
        python_version == config["python"]["expected_version"],
        python_version,
    )

    # Unreal project
    project_file = resolve_project_file(config)
    add("Project file", project_file.is_file(), project_file)

    # Blender executable
    blender = resolve_blender(config)
    add("Blender executable", blender.is_file(), blender)

    if blender.is_file():
        try:
            result = run_command([blender, "--version"])
            expected = config["blender"]["expected_version"]
            lines = result.stdout.splitlines()
            first_line = lines[0] if lines else "No output"
            detected = first_line.split()

            add(
                "Blender version",
                result.returncode == 0
                and len(detected) >= 2
                and detected[0] == "Blender"
                and detected[1] == expected,
                first_line,
            )

            result = run_command([
                blender,
                "--background",
                "--factory-startup",
                "--python-exit-code", "1",
                "--python-expr",
                "import bpy; print('BPy_TEST_SUCCESS')",
            ])

            add(
                "Blender Python API",
                result.returncode == 0
                and "BPy_TEST_SUCCESS" in result.stdout,
                "Background automation test",
            )

        except Exception as error:
            add("Blender diagnostics", False, error)

    # Unreal executable
    unreal = resolve_unreal(config)
    add("Unreal executable", unreal.is_file(), unreal)

    # Unreal version
    build_file = (
        unreal.parents[2]
        / "Build"
        / "Build.version"
    )

    try:
        with build_file.open("r", encoding="utf-8-sig") as file:
            build = json.load(file)

        version = (
            f"{build['MajorVersion']}."
            f"{build['MinorVersion']}"
        )

        add(
            "Unreal version",
            version == config["unreal"]["expected_version"],
            version,
        )

    except Exception as error:
        add("Unreal version", False, error)

    return results
