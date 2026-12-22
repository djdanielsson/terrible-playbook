"""Fixture filter that only formats a string."""


def identity(value: str) -> str:
    """Return the supplied value."""
    return value


class FilterModule:
    """Expose the fixture filter."""

    def filters(self) -> dict[str, object]:
        """Return the available filters."""
        return {"identity": identity}
