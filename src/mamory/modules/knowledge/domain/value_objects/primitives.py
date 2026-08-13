from typing import Self

from mamory.modules.knowledge.domain.exceptions import InvariantViolation


class NonEmptyString(str):
    __slots__ = ()

    def __new__(cls, value: str) -> Self:
        if not value.strip():
            raise InvariantViolation(f"{cls.__name__} cannot be blank")
        return super().__new__(cls, value)
