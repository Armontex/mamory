from dishka import Provider, Scope, provide  # pyright: ignore[reportUnknownVariableType]

from mamory.config.settings import Settings, get_settings


class SettingsProvider(Provider):
    scope = Scope.APP

    @provide
    def settings(self) -> Settings:
        return get_settings()
