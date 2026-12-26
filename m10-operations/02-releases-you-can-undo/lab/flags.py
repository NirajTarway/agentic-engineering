"""Feature flags: off unless somebody switched them on, and never for ever."""
import hashlib


def is_on(flags, name, user, today):
    raise NotImplementedError("unknown or past its end date: off; else a stable share of users")


def expired(flags, today):
    raise NotImplementedError("sorted (name, owner) of flags past their end date")
