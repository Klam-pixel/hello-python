"""Week 5 practice: normalize a word and count its characters."""


def normalize_and_count(word: str) -> tuple[str, int]:
    """Return a lowercase version of word and its character count.

    Example: normalize_and_count("BoLt") returns ("bolt", 4).
    """
    # TODO: use lower() to make the word lowercase, then len() to count it.
    # Return both values as a tuple: (lowercase_word, character_count).
    #return word.lower() + len(word)
    return (word.lower(), len(word))
