"""Fixture filter that only formats a string."""


def identity(value):
    """Return the supplied value."""
    return value


class FilterModule:
    """Expose the fixture filter."""

    def filters(self):
        """Return the available filters."""
        return {"identity": identity}
