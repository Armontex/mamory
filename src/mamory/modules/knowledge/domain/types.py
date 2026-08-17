from collections.abc import Callable
from datetime import datetime
from uuid import UUID

Clock = Callable[[], datetime]
IDGen = Callable[[], UUID]

type JsonScalar = int | float | str | bool | None

type JsonValue = JsonScalar | list[JsonValue] | dict[str, JsonValue]

type JsonObject = dict[str, JsonValue]
