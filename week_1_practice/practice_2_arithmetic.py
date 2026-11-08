"""Practice 2: parameters, arithmetic, and return values.

Objectives:
1. Add two numbers and return the answer.
2. Add a bonus value to the sum of two numbers.

Run with: python practice_2_arithmetic.py
The checks at the bottom show whether your answers match the examples.
"""

def add_numbers(first: int, second: int) -> int:
    """Return the sum of first and second."""
    # TODO: return the sum.
    return first + second


def add_bonus(first: int, second: int, bonus: int) -> int:
    """Return first + second + bonus."""
    # TODO: use add_numbers() and include the bonus.
   # return first + second + bonus
    first_sum:int = add_numbers(first, second)
    second_sum:int = add_numbers(first_sum,bonus)
    return second_sum
    


