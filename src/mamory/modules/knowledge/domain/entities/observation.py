from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from uuid import UUID

from mamory.modules.knowledge.domain.enums import ObservationKind, ObservationSource
from mamory.modules.knowledge.domain.types import Clock, IDGen
from mamory.modules.knowledge.domain.value_objects.primitives import NonEmptyString


@dataclass(frozen=True, slots=True)
class Observation:
    id: UUID
    kind: ObservationKind
    content: NonEmptyString
    context: NonEmptyString | None
    cwd: Path
    source: ObservationSource
    source_session_id: NonEmptyString
    source_event_id: NonEmptyString
    observed_at: datetime

    @classmethod
    def create(
        cls,
        *,
        kind: ObservationKind,
        content: str,
        context: str,
        cwd: Path,
        source: ObservationSource,
        source_session_id: str,
        source_event_id: str,
        id_gen: IDGen,
        clock: Clock,
    ) -> Observation:
        return Observation(
            id=id_gen(),
            kind=kind,
            content=NonEmptyString(content),
            context=NonEmptyString(context),
            cwd=cwd,
            source=source,
            source_session_id=NonEmptyString(source_session_id),
            source_event_id=NonEmptyString(source_event_id),
            observed_at=clock(),
        )
