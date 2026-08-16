from pathlib import Path

from sqlalchemy import Text, TypeDecorator
from sqlalchemy.engine.interfaces import Dialect


class PathType(TypeDecorator[Path]):
    impl = Text
    cache_ok = True

    def process_bind_param(
        self,
        value: Path | None,
        dialect: Dialect,
    ) -> str | None:
        return str(value) if value is not None else None

    def process_result_value(self, value: str | None, dialect: Dialect) -> Path | None:
        return Path(value) if value is not None else None
