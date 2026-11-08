"""Practice 1: functions, strings, and return values.

Objectives:
1. Write a function that builds a greeting using a name.
2. Write a function that reports how many characters are in a name.

Run with: python practice_1_functions.py
The checks at the bottom show whether your answers match the examples.
"""

def make_greeting(name: str) -> str:
    """Return a greeting like 'ola world Kyle'."""
    # TODO: build and return the greeting. Do not print it here.
    return  "ola world " + name


def name_length(name: str) -> int:
    """Return the number of characters in name."""
    # TODO: use len() and return the result.
    return len(name)



