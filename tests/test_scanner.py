from pathlib import Path

from codescan.rules import default_rules
from codescan.scanner import scan_path


def test_unreadable_file_is_skipped(tmp_path, monkeypatch):
    (tmp_path / "a.py").write_text("x = 1\n", encoding="utf-8")

    def fail(*args, **kwargs):
        raise PermissionError("нет доступа")

    monkeypatch.setattr(Path, "read_text", fail)
    assert scan_path(tmp_path, default_rules()) == []
