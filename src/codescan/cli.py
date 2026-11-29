"""Интерфейс командной строки."""

import argparse
import sys
from pathlib import Path

from codescan.models import Severity
from codescan.reporter import format_json, format_text
from codescan.rules import DEFAULT_MAX_LINE_LENGTH, default_rules
from codescan.scanner import scan_path


def main(argv: list[str] | None = None) -> int:
    """Точка входа. Коды: 0 — ок, 1 — найдены проблемы, 2 — ошибка запуска."""
    parser = argparse.ArgumentParser(prog="codescan", description="Статический анализ кода")
    parser.add_argument("path", type=Path, help="файл или каталог")
    parser.add_argument("--max-line-length", type=int, default=DEFAULT_MAX_LINE_LENGTH)
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--fail-on", choices=["info", "warning", "error"], default="error")
    args = parser.parse_args(argv)

    if args.max_line_length < 1:
        print("--max-line-length должен быть больше 0", file=sys.stderr)
        return 2

    if not args.path.exists():
        print(f"Путь не найден: {args.path}", file=sys.stderr)
        return 2

    findings = scan_path(args.path, default_rules(args.max_line_length))
    formatter = format_json if args.format == "json" else format_text
    print(formatter(findings))

    threshold = Severity[args.fail_on.upper()]
    return 1 if any(f.severity >= threshold for f in findings) else 0
