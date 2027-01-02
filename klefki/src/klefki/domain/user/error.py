from typing import ClassVar

from klefki.domain.error import DomainError


class UserError(DomainError):
    default_message: ClassVar[str] = "user error"


class EmailRequired(UserError):
    default_message: ClassVar[str] = "email is required"


class InvalidEmail(UserError):
    default_message: ClassVar[str] = "invalid email"


class PasswordRequired(UserError):
    default_message: ClassVar[str] = "password is required"


class FirstNameRequired(UserError):
    default_message: ClassVar[str] = "first name is required"


class LastNameRequired(UserError):
    default_message: ClassVar[str] = "last name is required"

class RoleRequired(UserError):
    default_message: ClassVar[str] = "user role is required"
