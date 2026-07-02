"""Pipeline orchestration."""

from __future__ import annotations

from typing import Any

from nrt.processing.transform import transform_records
from nrt.quality.checks import run_quality_checks


class Pipeline:
    def __init__(self, config: dict[str, Any]) -> None:
        self.config = config
        self.name = config["pipeline"]["name"]

    def run(self) -> None:
        records = [{"id": 1, "value": "example"}]
        records = transform_records(records)
        run_quality_checks(records, self.config.get("quality", {}))
        print(f"Pipeline '{self.name}' completed with {len(records)} record(s).")
