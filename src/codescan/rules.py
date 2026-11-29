"""Правила анализа. Новое правило = новый класс или экземпляр PatternRule."""

import re
from abc import ABC, abstractmethod

from codescan.models import Severity

DEFAULT_MAX_LINE_LENGTH = 100


class Rule(ABC):
    """Базовое правило: проверяет одну строку."""

    rule_id: str
    severity: Severity

    @abstractmethod
    def check(self, line: str) -> str | None:
        """Вернуть текст замечания или None, если строка в порядке."""


class PatternRule(Rule):
    """Правило на основе регулярного выражения."""

    def __init__(self, rule_id: str, severity: Severity, pattern: str, message: str):
        self.rule_id = rule_id
        self.severity = severity
        self.message = message
        self._regex = re.compile(pattern, re.IGNORECASE)

    def check(self, line: str) -> str | None:
        return self.message if self._regex.search(line) else None


class LineLengthRule(Rule):
    """Строка длиннее лимита."""

    rule_id = "LEN001"
    severity = Severity.WARNING

    def __init__(self, max_length: int = DEFAULT_MAX_LINE_LENGTH):
        self.max_length = max_length

    def check(self, line: str) -> str | None:
        length = len(line.rstrip("\r\n"))
        if length > self.max_length:
            return f"Длина строки {length} превышает лимит {self.max_length}"
        return None


def default_rules(max_line_length: int = DEFAULT_MAX_LINE_LENGTH) -> list[Rule]:
    """Набор правил по умолчанию."""
    return [
        PatternRule(
            "TODO001",
            Severity.INFO,
            r"(?:#|//|/\*|<!--).*?\b(?:TODO|FIXME|XXX|HACK)\b",
            "Найден маркер незавершённой работы в комментарии",
        ),
        LineLengthRule(max_line_length),
        PatternRule("DNG001", Severity.ERROR, r"(?<![\w.])eval\s*\(", "Использование функции eval"),
        PatternRule("DNG002", Severity.ERROR, r"(?<![\w.])exec\s*\(", "Использование функции exec"),
        PatternRule("DNG003", Severity.ERROR, r"\bos\.system\s*\(", "Вызов os.system"),
        PatternRule("DNG004", Severity.ERROR, r"shell\s*=\s*True", "Запуск процесса с shell=True"),
        PatternRule(
            "DNG005", Severity.ERROR, r"\bpickle\.loads?\s*\(", "Небезопасная десериализация pickle"
        ),
        PatternRule(
            "DNG006", Severity.WARNING, r"\byaml\.load\s*\((?!.*Loader)", "yaml.load без Loader"
        ),
        PatternRule(
            "DNG007",
            Severity.ERROR,
            r"\b(?:password|passwd|secret|api_key|token)\s*=\s*[\"'][^\"']+[\"']",
            "Возможный захардкоженный секрет",
        ),
    ]
