from collections.abc import Callable
from datetime import datetime
from uuid import UUID

Clock = Callable[[], datetime]
IDGen = Callable[[], UUID]
