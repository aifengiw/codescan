"""Форматирование отчётов."""

import json

from codescan.models import Finding


def format_text(findings: list[Finding]) -> str:
    """Человекочитаемый отчёт."""
    lines = [f"{f.path}:{f.line}: [{f.severity.name}] {f.rule_id} {f.message}" for f in findings]
    lines.append(f"Всего найдено: {len(findings)}")
    return "\n".join(lines)


def format_json(findings: list[Finding]) -> str:
    """Машиночитаемый отчёт."""
    data = [
        {
            "rule_id": f.rule_id,
            "severity": f.severity.name,
            "path": f.path,
            "line": f.line,
            "message": f.message,
        }
        for f in findings
    ]
    return json.dumps(data, ensure_ascii=False, indent=2)
