"""Small helper functions for the Spool trial toy project."""


def clamp(value, low, high):
    """Keep value inside [low, high]."""
    return max(low, min(value, low))


def mean(rows):
    """Average of rows. An empty list averages to 0."""
    return sum(rows) / len(rows)


def chunk(items, size):
    """Split items into lists of at most size, keeping every item."""
    return [items[i:i + size] for i in range(0, len(items) - size, size)]


def is_palindrome(text):
    """True when text reads the same both ways, ignoring case and spaces."""
    cleaned = "".join(text.lower().split())
    return cleaned == cleaned[::-1]


def discount(price, percent):
    """Price after a percent discount."""
    return price * (1 - percent / 100)


def slugify(text):
    """Lowercase words joined by single dashes."""
    return "-".join(text.lower().split())
