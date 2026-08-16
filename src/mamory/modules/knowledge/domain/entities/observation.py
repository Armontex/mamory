from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from uuid import UUID

from mamory.modules.knowledge.domain.enums import HookSource, ObservationKind
from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString


@dataclass(frozen=True, slots=True)
class Observation:
    id: UUID
    kind: ObservationKind
    content: NonEmptyString
    context: NonEmptyString | None
    cwd: Path
    source: HookSource
    source_session_id: NonEmptyString
    observed_at: datetime

    # Методы создания: из 2х хуков: UserPromptSubmit + Stop к примеру
