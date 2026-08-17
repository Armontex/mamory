"""Update hook event identity and compact-event support.

Revision ID: 20e86ee2abe6
Revises: 15f5bb55519c
Create Date: 2026-08-17 18:21:49.733672

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

from mamory.infra.database.types.path import PathType

# revision identifiers, used by Alembic.
revision: str = "20e86ee2abe6"
down_revision: str | Sequence[str] | None = "15f5bb55519c"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

def upgrade() -> None:
    """Add an independent UUID identity and allow session-level events."""
    new_hook_events = op.create_table(
        "_hook_events_new",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "source",
            sa.Enum(
                "claude",
                "codex",
                name=op.f("ck_hook_events_source"),
                native_enum=False,
                create_constraint=True,
            ),
            nullable=False,
        ),
        sa.Column("session_id", sa.Uuid(), nullable=False),
        sa.Column("prompt_id", sa.Uuid(), nullable=True),
        sa.Column("transcript_path", PathType(), nullable=False),
        sa.Column("cwd", PathType(), nullable=False),
        sa.Column(
            "hook_event_name",
            sa.Enum(
                "UserPromptSubmit",
                "Stop",
                "PreCompact",
                "PostCompact",
                name=op.f("ck_hook_events_hook_event_name"),
                native_enum=False,
                create_constraint=True,
            ),
            nullable=False,
        ),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("ingested_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("processed_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id", name="pk_hook_events"),
    )

    hook_events = _hook_events_table()
    op.execute(
        new_hook_events.insert().from_select(
            [
                "id",
                "source",
                "session_id",
                "prompt_id",
                "transcript_path",
                "cwd",
                "hook_event_name",
                "payload",
                "ingested_at",
                "processed_at",
            ],
          sa.select(
                sa.func.lower(sa.func.hex(sa.func.randomblob(16))),
                hook_events.c.source,
                hook_events.c.session_id,
                hook_events.c.prompt_id,
                hook_events.c.transcript_path,
                hook_events.c.cwd,
                hook_events.c.hook_event_name,
                hook_events.c.payload,
                hook_events.c.ingested_at,
                hook_events.c.processed_at,
            ),
        )
    )

    op.drop_table("hook_events")
    op.rename_table("_hook_events_new", "hook_events")
    _create_indexes()


def downgrade() -> None:
    """Restore prompt-scoped hook events and discard compact events."""
    old_hook_events = op.create_table(
        "_hook_events_old",
        sa.Column(
            "source",
            sa.Enum(
                "claude",
                "codex",
                name=op.f("ck_hook_events_source"),
                native_enum=False,
                create_constraint=True,
            ),
            nullable=False,
        ),
        sa.Column("session_id", sa.Uuid(), nullable=False),
        sa.Column("prompt_id", sa.Uuid(), nullable=False),
        sa.Column("transcript_path", PathType(), nullable=False),
        sa.Column("cwd", PathType(), nullable=False),
        sa.Column(
            "hook_event_name",
            sa.Enum(
                "UserPromptSubmit",
                "Stop",
                name=op.f("ck_hook_events_hook_event_name"),
                native_enum=False,
                create_constraint=True,
            ),
            nullable=False,
        ),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("ingested_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("processed_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint(
            "source",
            "prompt_id",
            "hook_event_name",
            name="pk_hook_event",
        ),
    )

    hook_events = _hook_events_table()
    op.execute(
        old_hook_events.insert().from_select(
            [
                "source",
                "session_id",
                "prompt_id",
                "transcript_path",
                "cwd",
                "hook_event_name",
                "payload",
                "ingested_at",
                "processed_at",
            ],
            sa.select(
                hook_events.c.source,
                hook_events.c.session_id,
                hook_events.c.prompt_id,
                hook_events.c.transcript_path,
                hook_events.c.cwd,
                hook_events.c.hook_event_name,
                hook_events.c.payload,
                hook_events.c.ingested_at,
                hook_events.c.processed_at,
            ).where(
                hook_events.c.prompt_id.is_not(None),
                hook_events.c.hook_event_name.in_(("UserPromptSubmit", "Stop")),
            ),
        )
    )

    op.drop_table("hook_events")
    op.rename_table("_hook_events_old", "hook_events")
    op.create_index(
        "ix_hook_events_unprocessed_ingested_at",
        "hook_events",
        ["ingested_at"],
        sqlite_where=sa.text("processed_at IS NULL"),
    )


def _hook_events_table() -> sa.TableClause:
    return sa.table(
        "hook_events",
        sa.column("source"),
        sa.column("session_id"),
        sa.column("prompt_id"),
        sa.column("transcript_path"),
        sa.column("cwd"),
        sa.column("hook_event_name"),
        sa.column("payload"),
        sa.column("ingested_at"),
        sa.column("processed_at"),
    )


def _create_indexes() -> None:
    op.create_index(
        "uq_hook_events_prompt_event",
        "hook_events",
        ["source", "prompt_id", "hook_event_name"],
        unique=True,
        sqlite_where=sa.text("prompt_id IS NOT NULL"),
    )
    op.create_index(
        "ix_hook_events_unprocessed_ingested_at",
        "hook_events",
        ["ingested_at"],
        sqlite_where=sa.text("processed_at IS NULL"),
    )
