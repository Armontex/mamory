from pathlib import Path

from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)


def create_engine(
    *,
    path: Path,
    echo: bool = False,
) -> AsyncEngine:
    db_path = path.expanduser().resolve()
    db_path.parent.mkdir(parents=True, exist_ok=True)

    url = URL.create(
        drivername="sqlite+aiosqlite",
        database=str(db_path),
    )
    return create_async_engine(
        url,
        echo=echo,
        connect_args={
            "autocommit": False,
            "timeout": 5.0,
        },
    )


def create_session_factory(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
    )
