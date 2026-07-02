"""Configuration loading utilities."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def load_config(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(
            f"Config not found: {path}. Copy config/config.example.yaml to config/config.yaml."
        )

    with path.open() as handle:
        return yaml.safe_load(handle)
