from pydantic_settings import BaseSettings, SettingsConfigDict


class SettingsModel(BaseSettings):
    model_config = SettingsConfigDict(
        env_nested_delimiter="__",
        env_file=".env",
        extra="ignore",
    )
