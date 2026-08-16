from enum import Enum
from typing import Any

from sqlalchemy import Enum as SAEnum

from mamory.modules.knowledge.domain.enums import HookEventName, HookSource


def _validate_callable(enum: type[Enum]) -> list[Any]:
    return [i.value for i in enum]


SourceSE = SAEnum(
    HookSource,
    name="source",
    native_enum=False,
    create_constraint=True,
    validate_strings=True,
    values_callable=_validate_callable,
)

HookEventNameSE = SAEnum(
    HookEventName,
    name="hook_event_name",
    native_enum=False,
    create_constraint=True,
    validate_strings=True,
    values_callable=_validate_callable,
)
