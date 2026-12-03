# Text Key Utilities Demo

A small Python sample project for exercising bug reports, focused fixes, and regression tests.
Bug reports in this demo may describe intentionally seeded edge cases.

## Runtime and tests

Python 3.12, standard library only. No services, credentials, or third-party runtime dependencies.
Run the existing tests from the repository root:

```sh
python -m unittest discover -s tests -v
```

`text_key_utils.slugify(text)` converts words separated by whitespace into a lowercase,
hyphen-separated key. Leading and trailing whitespace is ignored and consecutive whitespace
separates words only once. Empty or whitespace-only input produces an empty string.
