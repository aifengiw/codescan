from codescan.models import Severity
from codescan.rules import LineLengthRule, default_rules
from codescan.scanner import scan_text


def ids(text, rules=None):
    return [f.rule_id for f in scan_text(text, "a.py", rules or default_rules())]


def test_todo_in_comment_is_found():
    findings = scan_text("x = 1  # TODO: fix later\n", "a.py", default_rules())
    assert len(findings) == 1
    assert findings[0].rule_id == "TODO001"
    assert findings[0].line == 1
    assert findings[0].severity == Severity.INFO


def test_line_over_limit_is_found():
    assert ids("a" * 101, [LineLengthRule(100)]) == ["LEN001"]


def test_line_exactly_at_limit_is_ok():
    assert ids("a" * 100, [LineLengthRule(100)]) == []


def test_eval_is_dangerous():
    assert ids("result = eval(user_input)") == ["DNG001"]


def test_literal_eval_is_not_flagged():
    assert ids("import ast\nvalue = ast.literal_eval(s)") == []


def test_hardcoded_password_is_found():
    assert ids('password = "hunter2"') == ["DNG007"]


def test_clean_code_has_no_findings():
    assert ids("def add(a, b):\n    return a + b\n") == []
