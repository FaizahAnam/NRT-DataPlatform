"""Data quality check runners."""

from __future__ import annotations

from typing import Any


def run_quality_checks(records: list[dict[str, Any]], quality_config: dict[str, Any]) -> None:
    if not quality_config.get("enabled", False):
        return

    for rule in quality_config.get("rules", []):
        if rule.get("name") == "not_null":
            column = rule["column"]
            for record in records:
                if record.get(column) is None:
                    raise ValueError(f"Quality check failed: {column} must not be null")
