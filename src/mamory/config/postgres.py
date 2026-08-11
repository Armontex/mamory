from urllib.parse import quote

from pydantic import Field, PostgresDsn, SecretStr

from mamory.config._base import SettingsModel


class PostgresSettings(SettingsModel):
    host: str = Field(default="postgres", min_length=1, validation_alias="POSTGRES_HOST")
    port: int = Field(default=5432, ge=1, le=65535, validation_alias="POSTGRES_PORT")
    user: str = Field(default="postgres", min_length=1, validation_alias="POSTGRES_USER")
    db: str = Field(default="postgres", min_length=1, validation_alias="POSTGRES_DB")
    password: SecretStr = Field(
        default=SecretStr("postgres"), min_length=1, validation_alias="POSTGRES_PASSWORD"
    )

    echo: bool = Field(default=False, validation_alias="POSTGRES_ECHO")

    @property
    def url(self) -> str:
        return str(
            PostgresDsn.build(
                scheme="postgres+asyncpg",
                username=quote(self.user, safe=""),
                password=quote(self.password.get_secret_value(), safe=""),
                host=self.host,
                port=self.port,
                path=self.db,
            )
        )
