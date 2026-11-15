"""Week 5 practice: concatenate a greeting and a name."""


def robot_greeting(robot_name: str) -> str:
    """Return a greeting such as "Hello, Bolt!" for the given robot_name."""
    # TODO: join "Hello, ", robot_name, and "!" with +.
    # return "Hello, " + robot_name + "!"
    # return"The %s who %s %s!" % (group, action, final_word)
    return "Hello, %s!" % (robot_name)