from dataclasses import dataclass
from uuid import UUID

from klefki.domain.event import DomainEvent


@dataclass(frozen=True, slots=True)
class UserRegistred(DomainEvent):
    aggregate_id: UUID


@dataclass(frozen=True, slots=True)
class UserEmailChanged(DomainEvent):
    aggregate_id: UUID


@dataclass(frozen=True, slots=True)
class UserPasswordChanged(DomainEvent):
    aggregate_id: UUID


@dataclass(frozen=True, slots=True)
class UserFirstNameChanged(DomainEvent):
    aggregate_id: UUID


@dataclass(frozen=True, slots=True)
class UserLastNameChanged(DomainEvent):
    aggregate_id: UUID
