"""Модели данных."""

from dataclasses import dataclass
from enum import IntEnum


class Severity(IntEnum):
    """Уровень важности находки."""

    INFO = 1
    WARNING = 2
    ERROR = 3


@dataclass(frozen=True)
class Finding:
    """Одна найденная проблема."""

    rule_id: str
    message: str
    path: str
    line: int
    severity: Severity
