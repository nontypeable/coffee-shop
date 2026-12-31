from typing import ClassVar


class DomainError(Exception): 
    default_message: ClassVar[str] = "domain error"

    def __init__(self, message: str | None = None):
        self.message = message or self.default_message
        super().__init__(self.message)
