from pathlib import Path

from pydantic import Field

from mamory.config._base import SettingsModel
from mamory.shared.data_dir import data_dir_path


class DatabaseSettings(SettingsModel):
    path: Path = Field(default=data_dir_path() / "mamory.db", validation_alias="DB_PATH")
    echo: bool = Field(default=False, validation_alias="DB_ECHO")
    busy_timeout_seconds: int = Field(default=5, validation_alias="DB_TIMEOUT_SECONDS")
