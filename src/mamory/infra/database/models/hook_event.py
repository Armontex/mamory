from datetime import datetime
from pathlib import Path
from uuid import UUID

from sqlalchemy import JSON, DateTime, Index, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from mamory.infra.database.models.base import Base
from mamory.infra.database.types.enums import HookEventNameSE, SourceSE
from mamory.infra.database.types.path import PathType
from mamory.infra.database.types.payloads import HookPayloadData
from mamory.modules.knowledge.domain.enums import HookEventName, HookSource


class HookEventModel(Base):
    __tablename__ = "hook_events"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    source: Mapped[HookSource] = mapped_column(SourceSE, nullable=False)
    session_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    prompt_id: Mapped[UUID | None] = mapped_column(Uuid(as_uuid=True), nullable=True)
    transcript_path: Mapped[Path] = mapped_column(PathType(), nullable=False)
    cwd: Mapped[Path] = mapped_column(PathType(), nullable=False)
    hook_event_name: Mapped[HookEventName] = mapped_column(HookEventNameSE, nullable=False)
    payload: Mapped[HookPayloadData] = mapped_column(JSON, nullable=False)
    ingested_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    processed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        Index(
            "uq_hook_events_prompt_event",
            source,
            prompt_id,
            hook_event_name,
            unique=True,
            sqlite_where=prompt_id.is_not(None),
        ),
        Index(
            "ix_hook_events_unprocessed_ingested_at",
            ingested_at,
            sqlite_where=processed_at.is_(None),
        ),
    )
