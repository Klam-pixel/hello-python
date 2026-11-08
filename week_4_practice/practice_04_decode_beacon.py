"""Week 4 practice: decode a message hidden at even indexes in a beacon."""


def decode_beacon(signal: str) -> str:
    """Return the message stored at indexes 0, 2, and 4 of signal.

    Example signal: "S4O2S" contains "SOS" at indexes 0, 2, and 4.
    """
    # TODO: get the characters at indexes 0, 2, and 4 with square brackets.
    # Join them together with + and return the decoded message.
    return signal[0] + signal[2]+ signal[4]