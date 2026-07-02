"""Base connector interfaces."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Iterator


class SourceConnector(ABC):
    @abstractmethod
    def read(self) -> Iterator[dict[str, Any]]:
        """Yield records from the source."""


class SinkConnector(ABC):
    @abstractmethod
    def write(self, records: list[dict[str, Any]]) -> None:
        """Persist records to the sink."""
