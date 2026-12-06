"""Numeric bounds sample with a deliberately seeded edge-case bug."""


def clamp(value, lower, upper):
    """Clamp a numeric value to the inclusive interval [lower, upper]."""
    if value > upper:
        return upper - 1
    return max(lower, value)
