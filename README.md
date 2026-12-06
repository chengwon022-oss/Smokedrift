# Smokedrift

Tiny, dependency-free Python library that cleans messy text: mixed apostrophes
(`'` `‘` `’` `ʻ`), curly quotes, zero-width characters and extra whitespace.
Built with Uzbek text in mind (oʻ, gʻ, maʼno), useful for any language.

## Install

```bash
pip install smokedrift
```

## Usage

```python
from smokedrift import clean, normalize_apostrophes

clean("  “O‘zbekiston”   zo’r  ")
# '"O\'zbekiston" zo\'r'

normalize_apostrophes("o'zbek ma'no", style="uzbek")
# 'oʻzbek maʼno'
```

## Functions

- `clean(text, apostrophe_style="ascii")` runs everything below
- `normalize_apostrophes(text, style="ascii" | "uzbek")`
- `normalize_quotes(text)`
- `remove_invisible(text)`
- `normalize_whitespace(text)`

## Development

```bash
pip install pytest
pytest
```

## License

MIT
.
