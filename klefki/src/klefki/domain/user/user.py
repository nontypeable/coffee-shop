"""Доменная логика сущности пользователя."""

import re
from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum, auto
from typing import Final, Self
from uuid import UUID, uuid4

from klefki.domain.event import DomainEvent
from klefki.domain.user.error import (
    EmailRequired,
    FirstNameRequired,
    InvalidEmail,
    LastNameRequired,
    PasswordRequired,
    RoleRequired,
)
from klefki.domain.user.event import (
    UserEmailChanged,
    UserFirstNameChanged,
    UserLastNameChanged,
    UserPasswordChanged,
    UserRegistred,
)

EMAIL_PATTERN: Final[re.Pattern] = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)

class UserRole(StrEnum):
    """Возможные пользовательские роли."""
    CUSTOMER = auto()
    EMPLOYEE = auto()
    ADMIN = auto()


@dataclass
class User:
    """Доменная сущность пользователя.

    Notes:
        - email (str): обязательное поле, проходящее проверку через регулярное выражение.
        - password_hash (str): обязательное поле, в repr(obj) не выводится.
        - first_name (str): обязательное поле.
        - last_name (str): обязательное поле.
        - role (UserRole): обязательное поле.
    """
    email: str
    password_hash: str = field(repr=False)
    first_name: str
    last_name: str
    role: UserRole = UserRole.CUSTOMER

    _events: list[DomainEvent] = field(default_factory=list, init=False, repr=False)

    id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        """Проверка инвариантов после создания объекта.

        Raises:
            EmailRequired: если поле ``email`` у объекта пустое.
            InvalidEmail: если поле ``email`` не соответствует регулярному выражению, описвающему формат адреса электронной почты. 
            PasswordRequired: если поле ``password_hash`` у объекта пустое.
            FirstNameRequired: если поле ``first_name`` у объекта пустое.
            LastNameRequired: если поле ``last_name`` у объекта пустое.
            RoleRequired: если поле ``role`` у объекта пустое.
        """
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

        if not self.role:
            raise RoleRequired()

    @classmethod
    def register(
        cls,
        email: str,
        password_hash: str,
        first_name: str,
        last_name: str,
        now: datetime,
    ) -> Self:
        user = cls(email, password_hash, first_name, last_name)
        user._events.append(UserRegistred(aggregate_id=user.id, occured_at=now))
        return user

    def change_email(self, new_email: str, now: datetime) -> None:
        new_email = new_email.strip()

        if self.email == new_email:
            return
        if not new_email:
            raise EmailRequired()
        if not re.match(EMAIL_PATTERN, new_email):
            raise InvalidEmail()

        self.email = new_email
        self._events.append(UserEmailChanged(aggregate_id=self.id, occured_at=now))

    def change_password_hash(self, new_password_hash: str, now: datetime) -> None:
        """

        """
        if self.password_hash == new_password_hash:
            return

        if not new_password_hash:
            raise PasswordRequired()

        self.password_hash = new_password_hash
        self._events.append(UserPasswordChanged(aggregate_id=self.id, occured_at=now))

    def change_first_name(self, new_first_name: str, now: datetime) -> None:
        """Изменить имя пользователя.

        Args:
            new_first_name (str): новое имя пользователя.
            now (datetime): время фиксации изменения в агрегате (UTC, timezone-aware).

        Raises:
            FirstNameRequired: если имя после очистки оказалось пустым.
        """
        new_first_name = new_first_name.strip()

        if self.first_name == new_first_name:
            return

        if not new_first_name:
            raise FirstNameRequired()

        self.first_name = new_first_name
        self._events.append(UserFirstNameChanged(aggregate_id=self.id, occured_at=now))

    def change_last_name(self, new_last_name: str, now: datetime) -> None:
        """Изменить фамилию пользователя.

        Args:
            new_last_name (str): новая фамилия пользователя.
            now (datetime): время фиксации изменения в агрегате (UTC, timezone-aware).

        Raises:
            LastNameRequired: если фамилия после очистки оказалась пустой.
        """
        new_last_name = new_last_name.strip()

        if self.last_name == new_last_name:
            return

        if not new_last_name:
            raise LastNameRequired()

        self.last_name = new_last_name
        self._events.append(UserLastNameChanged(aggregate_id=self.id, occured_at=now))

    def pull_events(self) -> list[DomainEvent]:
        """Получить все доменные события пользователя.

        Буфер событий при этом очищается!

        Returns:
            list[DomainEvent]: список всех доменных событий пользователя.
        """
        result = list(self._events)
        self._events.clear()
        return result
