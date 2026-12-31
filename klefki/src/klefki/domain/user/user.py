import re
from abc import ABC
from dataclasses import dataclass, field
from typing import ClassVar, Final
from uuid import UUID, uuid4

from klefki.domain.event import DomainEvent
from klefki.domain.user.error import (
    EmailRequired,
    FirstNameRequired,
    InvalidEmail,
    LastNameRequired,
    PasswordRequired,
)

EMAIL_PATTERN: Final[re.Pattern] = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)


@dataclass
class User(ABC):
    kind: ClassVar[str] = "user"

    email: str
    password_hash: str = field(repr=False)
    first_name: str
    last_name: str

    _events: list[DomainEvent] = field(default_factory=list, init=False, repr=False)

    id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        self.email = self.email.strip()
        if not self.email:
            raise EmailRequired()
        if not re.match(EMAIL_PATTERN, self.email):
            raise InvalidEmail()

        if not self.password_hash:
            raise PasswordRequired()

        self.first_name = self.first_name.strip()
        if not self.first_name:
            raise FirstNameRequired()

        self.last_name = self.last_name.strip()
        if not self.last_name:
            raise LastNameRequired()

    def change_email(self, new_email: str) -> None: ...

    def change_password_hash(self, new_password_hash: str) -> None: ...

    def change_first_name(self, new_first_name: str) -> None: ...

    def change_last_name(self, new_last_name: str) -> None: ...


@dataclass
class Customer(User):
    kind: ClassVar[str] = "customer"


@dataclass
class Employee(User):
    kind: ClassVar[str] = "employee"


@dataclass
class Admin(User):
    kind: ClassVar[str] = "admin"
