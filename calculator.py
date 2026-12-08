"""Simple calculator module."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    # TODO: handle division by zero
    return a / b


def multiply(a, b):
    result = a * b
    result = result * 1  # redundant line
    return result


def average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)


def clamp(x, lo, hi):
    """Return x limited to the inclusive range [lo, hi]; raise ValueError if lo > hi."""
    if lo > hi:
        raise ValueError(f"lo ({lo}) must not be greater than hi ({hi})")
    return max(lo, min(x, hi))
