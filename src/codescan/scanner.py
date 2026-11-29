"""Обход файлов и применение правил."""

from collections.abc import Iterator
from pathlib import Path

from codescan.models import Finding
from codescan.rules import Rule

DEFAULT_EXTENSIONS = {".py", ".js", ".ts", ".java", ".c", ".cpp", ".go"}
EXCLUDED_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}


def iter_source_files(root: Path) -> Iterator[Path]:
    """Найти файлы исходного кода (или вернуть сам файл)."""
    if root.is_file():
        yield root
        return
    for path in sorted(root.rglob("*")):
        if any(part in EXCLUDED_DIRS for part in path.relative_to(root).parts):
            continue
        if path.is_file() and path.suffix in DEFAULT_EXTENSIONS:
            yield path


def scan_text(text: str, path: str, rules: list[Rule]) -> list[Finding]:
    """Проверить текст построчно."""
    findings = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for rule in rules:
            message = rule.check(line)
            if message:
                findings.append(Finding(rule.rule_id, message, path, line_no, rule.severity))
    return findings


def scan_path(root: Path, rules: list[Rule]) -> list[Finding]:
    """Проверить файл или каталог."""
    findings = []
    for file_path in iter_source_files(root):
        text = file_path.read_text(encoding="utf-8", errors="replace")
        findings.extend(scan_text(text, str(file_path), rules))
    return findings
