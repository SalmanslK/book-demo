"""The one error the library raises: a rule the FSD states, with the FSD's own message."""


class RuleError(Exception):
    """A request the FSD refuses. `message` is the exact text the FSD gives."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message
