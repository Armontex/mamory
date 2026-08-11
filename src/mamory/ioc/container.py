from dishka import AsyncContainer, Provider, make_async_container

from mamory.ioc.providers.postgres import PostgresProvider
from mamory.ioc.providers.settings import SettingsProvider

_APP_PROVIDERS: tuple[Provider, ...] = (
    SettingsProvider(),
    PostgresProvider(),
)


def make_app_container(*overrides: Provider) -> AsyncContainer:
    return make_async_container(*_APP_PROVIDERS, *overrides)
