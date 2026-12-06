import pytest

from smokedrift import (
    clean,
    normalize_apostrophes,
    normalize_quotes,
    normalize_whitespace,
    remove_invisible,
)


def test_ascii_apostrophes():
    assert normalize_apostrophes("o‘zbek g’oya ma`no") == "o'zbek g'oya ma'no"


def test_uzbek_apostrophes():
    out = normalize_apostrophes("o'zbek G`oya ma'no", style="uzbek")
    assert out == "o\u02bbzbek G\u02bboya ma\u02bcno"


def test_bad_style():
    with pytest.raises(ValueError):
        normalize_apostrophes("x", style="nope")


def test_quotes():
    assert normalize_quotes("“salom” «dunyo»") == '"salom" "dunyo"'


def test_invisible():
    assert remove_invisible("a\u200bb\ufeffc") == "abc"


def test_whitespace():
    assert normalize_whitespace("  a   b \u00a0c \r\n\r\n\r\n\r\n d  ") == "a b c\n\nd"


def test_clean_pipeline():
    assert clean("  “O‘zbekiston”   \u200b zo’r  ") == '"O\'zbekiston" zo\'r'


def test_empty():
    assert clean("") == ""
