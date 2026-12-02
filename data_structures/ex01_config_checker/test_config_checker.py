import pytest

from data_structures._impl import load

impl = load(__package__)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('{"a": [1, 2]}', None),
        ('{"a": [1, 2}', 11),
        ('{"note": "use ] freely"}', None),
        ("[1, 2", 0),
        ('{"a": "oops}', 6),
    ],
    ids=["valid", "wrong-closer", "bracket-in-string", "unclosed-bracket", "unclosed-string"],
)
def test_readme_examples(text, expected):
    assert impl.first_error(text) == expected


def test_empty_text_is_valid():
    assert impl.first_error("") is None


def test_text_without_brackets_is_valid():
    assert impl.first_error("name = demo, retries = 3") is None


def test_lone_closer():
    assert impl.first_error(")") == 0


def test_crossed_brackets():
    assert impl.first_error("([)]") == 2


def test_reports_innermost_unclosed_opener():
    assert impl.first_error("{[(") == 2


def test_closer_inside_string_then_outer_unclosed():
    # The ] is inside the string; the [ at index 0 is never closed.
    assert impl.first_error('["]"') == 0


def test_unclosed_string_inside_brackets():
    assert impl.first_error('("a)') == 1


def test_extra_closer_after_valid_prefix():
    assert impl.first_error("f(a[1], {b: 2}))") == 15


def test_very_deep_nesting():
    n = 50_000
    assert impl.first_error("(" * n + ")" * n) is None
    assert impl.first_error("(" * n + ")" * (n - 1)) == 0
