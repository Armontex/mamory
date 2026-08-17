class DomainError(Exception):
    """Base domain-level error."""


class InvariantViolation(DomainError): ...


class InvalidHookEventGroup(DomainError): ...
