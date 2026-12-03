"""Small text normalization helpers."""


def slugify(text: str) -> str:
    """Convert whitespace-separated words into a lowercase hyphenated key."""
    return text.strip().lower().replace(" ", "-")
