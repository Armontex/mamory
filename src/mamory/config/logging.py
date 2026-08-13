from enum import StrEnum

from pydantic import Field

from mamory.config._base import SettingsModel


class LogLevel(StrEnum):
    """Named rather than a bare string: the value is handed to stdlib logging,
    so a typo ("WARN" for "WARNING") is rejected nowhere — it silently resolves
    to the default level and the operator never learns why."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogFormat(StrEnum):
    JSON = "json"
    CONSOLE = "console"


class LoggingSettings(SettingsModel):
    log_level: LogLevel = Field(default=LogLevel.INFO, validation_alias="LOG_LEVEL")
    log_format: LogFormat = Field(default=LogFormat.CONSOLE, validation_alias="LOG_FORMAT")
