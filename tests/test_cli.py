from codescan.cli import main


def test_exit_code_1_on_error(tmp_path):
    (tmp_path / "bad.py").write_text("eval(x)\n", encoding="utf-8")
    assert main([str(tmp_path)]) == 1


def test_exit_code_0_on_clean(tmp_path):
    (tmp_path / "ok.py").write_text("x = 1\n", encoding="utf-8")
    assert main([str(tmp_path)]) == 0


def test_exit_code_2_on_missing_path():
    assert main(["/no/such/path"]) == 2


def test_exit_code_2_on_invalid_line_length(tmp_path):
    assert main([str(tmp_path), "--max-line-length", "0"]) == 2
