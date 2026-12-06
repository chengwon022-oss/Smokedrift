"""Core text cleaning functions."""

from __future__ import annotations

import re

# Characters that people type or paste as an apostrophe.
_APOSTROPHES = "'`´‘’ʻʼʹ′ʽʾʿ"
_APOS_RE = re.compile(f"[{re.escape(_APOSTROPHES)}]")

_DOUBLE_QUOTES = "“”„‟«»″"
_DOUBLE_RE = re.compile(f"[{re.escape(_DOUBLE_QUOTES)}]")

_INVISIBLE_RE = re.compile("[\u200b\u200c\u200d\u2060\ufeff\u00ad]")
_SPACES_RE = re.compile(r"[^\S\n]+")  # any whitespace except newline
_BLANK_LINES_RE = re.compile(r"\n{3,}")


def normalize_apostrophes(text: str, style: str = "ascii") -> str:
    """Unify all apostrophe-like characters.

    style="ascii":  every variant becomes a plain ``'``.
    style="uzbek":  after o/g -> ``ʻ`` (U+02BB, as in oʻ, gʻ);
                    elsewhere -> ``ʼ`` (U+02BC, as in maʼno).
    """
    if style == "ascii":
        return _APOS_RE.sub("'", text)
    if style == "uzbek":
        # Single pass so the ʻ we insert is never re-converted to ʼ.
        pattern = re.compile(f"([OoGg])?([{re.escape(_APOSTROPHES)}])")

        def repl(m: re.Match) -> str:
            if m.group(1):
                return m.group(1) + "\u02bb"
            return "\u02bc"

        return pattern.sub(repl, text)
    raise ValueError("style must be 'ascii' or 'uzbek'")


def normalize_quotes(text: str) -> str:
    """Turn curly or angle double quotes into plain ``"``."""
    return _DOUBLE_RE.sub('"', text)


def remove_invisible(text: str) -> str:
    """Remove zero-width characters, BOM and soft hyphens."""
    return _INVISIBLE_RE.sub("", text)


def normalize_whitespace(text: str) -> str:
    """Collapse repeated spaces, trim lines, limit blank lines to one."""
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\u00a0", " ")
    text = _SPACES_RE.sub(" ", text)
    text = "\n".join(line.strip() for line in text.split("\n"))
    return _BLANK_LINES_RE.sub("\n\n", text).strip()


def clean(text: str, apostrophe_style: str = "ascii") -> str:
    """Run the full pipeline: invisible chars, apostrophes, quotes, whitespace."""
    text = remove_invisible(text)
    text = normalize_apostrophes(text, style=apostrophe_style)
    text = normalize_quotes(text)
    return normalize_whitespace(text)
