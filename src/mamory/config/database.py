from pathlib import Path

from pydantic import Field, field_validator

from mamory.config._base import SettingsModel
from mamory.utils.data_dir import data_dir_path

DB_ENDS: frozenset[str] = frozenset({".db", ".sqlite", ".sqlite3"})


class DatabaseSettings(SettingsModel):
    path: Path = Field(default=data_dir_path() / "mamory.db", validation_alias="DB_PATH")
    echo: bool = Field(default=False, validation_alias="DB_ECHO")
    busy_timeout_seconds: int = Field(default=5, ge=1, validation_alias="DB_TIMEOUT_SECONDS")

    @field_validator("path", mode="after")
    @classmethod
    def _validate_path(cls, value: Path) -> Path:
        if not value.is_file():
            raise ValueError("db path must be a file")
        if not value.name.endswith(tuple(DB_ENDS)):
            raise ValueError(f"db file must be end with: {', '.join(DB_ENDS)}")
        return value
