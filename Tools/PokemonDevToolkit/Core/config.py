"""Configuration loading and project path resolution."""

import json
from pathlib import Path

TOOLKIT_ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = TOOLKIT_ROOT.parents[1]
CONFIG_DIR = TOOLKIT_ROOT / "Config"


def load_config():
    config_path = CONFIG_DIR / "settings.local.json"

    if not config_path.is_file():
        raise FileNotFoundError(
            "Missing settings.local.json. "
            "Copy settings.example.json and configure local paths."
        )

    with config_path.open("r", encoding="utf-8-sig") as file:
        config = json.load(file)

    if config.get("schema_version") != 1:
        raise ValueError("Unsupported configuration schema.")

    return config


def resolve_project_file(config):
    return PROJECT_ROOT / config["project_file"]


def resolve_blender(config):
    return Path(config["blender"]["executable"])


def resolve_unreal(config):
    return (
        Path(config["unreal"]["engine_root"])
        / "Engine"
        / "Binaries"
        / "Win64"
        / "UnrealEditor.exe"
    )
