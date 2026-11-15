"""Week 4 lesson and practice: format a string with multiple values.

The percent operator can replace several ``%s`` placeholders at once. Put the
same number of values in a tuple after ``%`` as there are placeholders:

    message = "The %s who %s %s!" % ("Knights", "say", "Ni")
    print(message)  # The Knights who say Ni!

Try the function with different groups, actions, and final words.
"""


def knights_say(group: str, action: str, final_word: str) -> str:
    """Return a sentence such as "The Knights who say Ni!"."""
    # TODO: use three %s placeholders and format them with a tuple of values.
    return "The %s who %s %s!" % (group, action, final_word)
