import re
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import ClassVar, Final
from uuid import UUID, uuid4

from klefki.domain.error import DomainError

EMAIL_PATTERN: Final[re.Pattern] = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)


class UserError(DomainError):
    default_message: ClassVar[str] = "user error"


class EmailRequired(UserError):
    default_message: ClassVar[str] = "email is required"


class InvalidEmail(UserError):
    default_message: ClassVar[str] = "invalid email"


class FirstNameRequired(UserError):
    default_message: ClassVar[str] = "first name is required"


class LastNameRequired(UserError):
    default_message: ClassVar[str] = "last name is required"


@dataclass
class User(ABC):
    kind: ClassVar[str] = "user"

    email: str = field(repr=False)
    password_hash: str = field(repr=False)
    first_name: str
    last_name: str

    id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        self.email = self.email.strip()
        if not self.email:
            raise EmailRequired()
        if not re.match(EMAIL_PATTERN, self.email):
            raise InvalidEmail()

        self.first_name = self.first_name.strip()
        if not self.first_name:
            raise FirstNameRequired()

        self.last_name = self.last_name.strip()
        if not self.last_name:
            raise LastNameRequired()

    @abstractmethod
    def change_email(self, new_email: str) -> None: ...

    @abstractmethod
    def change_password_hash(self, new_password_hash: str) -> None: ...

    @abstractmethod
    def change_first_name(self, new_first_name: str) -> None: ...

    @abstractmethod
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
