"""List batching sample with an intentionally seeded edge-case bug."""


def chunked(values, size):
    """Split a list into consecutive lists with at most size elements each."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [values[index:index + size] for index in range(0, len(values) - size + 1, size)]
