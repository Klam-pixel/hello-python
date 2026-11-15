"""Week 5 practice: build a message from two string variables."""


def beacon_message(code_word: str, location: str) -> str:
    """Return a message such as "SOS from the moon base."""
    # TODO: concatenate code_word, " from ", location, and ".".
    # Keep the spaces inside the string " from ".
   # return code_word + " from " + location + "."
   #   return "The %s who %s %s!" % (group, action, final_word)
    return "%s from %s." % (code_word, location)