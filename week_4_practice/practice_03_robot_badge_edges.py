"""Week 4 practice: read the first and last characters of a robot badge."""


def badge_edges(badge: str) -> str:
    """Return the first and last characters of badge joined together."""
    # TODO: the first character is at index 0; the last can use index -1.
    # Join the two characters with + and return the result.
    return badge[0] + badge[-1]