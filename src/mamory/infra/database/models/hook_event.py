from datetime import datetime
from pathlib import Path
from uuid import UUID

from sqlalchemy import JSON, DateTime, Index, PrimaryKeyConstraint, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from mamory.infra.database.models.base import Base
from mamory.infra.database.types.enums import HookEventNameSE, SourceSE
from mamory.infra.database.types.path import PathType
from mamory.infra.database.types.payloads import HookPayloadData
from mamory.modules.knowledge.domain.enums import HookEventName, HookSource


class HookEventModel(Base):
    __tablename__ = "hook_events"

    source: Mapped[HookSource] = mapped_column(SourceSE, nullable=False)
    session_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    prompt_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    transcript_path: Mapped[Path] = mapped_column(PathType(), nullable=False)
    cwd: Mapped[Path] = mapped_column(PathType(), nullable=False)
    hook_event_name: Mapped[HookEventName] = mapped_column(HookEventNameSE, nullable=False)
    payload: Mapped[HookPayloadData] = mapped_column(JSON, nullable=False)
    ingested_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    processed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        PrimaryKeyConstraint(
            source,
            prompt_id,
            hook_event_name,
            name="pk_hook_event",
        ),
        Index(
            "ix_hook_events_unprocessed_ingested_at",
            ingested_at,
            sqlite_where=processed_at.is_(None),
        ),
    )
