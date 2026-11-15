"""Week 4 lesson and practice: format strings with the percent operator.

String formatting inserts a variable into a string. The ``%s`` placeholder is
replaced by a string value after the ``%`` operator:

    name = "Mike"
    greeting = "Hello %s" % (name)
    print(greeting)  # Hello Mike

For an integer, ``%02d`` pads the number with zeroes to a minimum width of two
characters. The ``0`` requests zero padding, ``2`` is the width, and ``d``
formats an integer:

    day = 6
    print("03 - %s - 2019" % (day))    # 03 - 6 - 2019
    print("03 - %02d - 2019" % (day))  # 03 - 06 - 2019

Try it in the functions below: use ``%s`` to format a greeting and ``%02d``
to format a date label.
"""


def format_greeting(name: str) -> str:
    """Return a greeting such as "Hello Mike" using %s formatting."""
    # TODO: use "Hello %s" and the % operator to insert name.
    return "Hello %s" % name


def format_date(day: int) -> str:
    """Return a date label such as "03 - 06 - 2019" for day 6.

    Use %02d so one-digit days are padded with a leading zero.
    """
    # TODO: format "03 - %02d - 2019" with the given day.
    return "03 - %02d - 2019" % day
