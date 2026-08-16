from dishka import AsyncContainer, Container, Provider, make_async_container, make_container

from mamory.config.settings import Settings
from mamory.ioc.providers.database import DatabaseProvider
from mamory.ioc.providers.knowledge import KnowledgeProvider
from mamory.ioc.providers.settings import SettingsProvider
from mamory.ioc.providers.utils import UtilsProvider

_APP_PROVIDERS: tuple[Provider, ...] = (
    SettingsProvider(),
    UtilsProvider(),
    DatabaseProvider(),
    KnowledgeProvider(),
)


def make_app_container(
    settings: Settings,
    *overrides: Provider,
) -> AsyncContainer:
    return make_async_container(
        *_APP_PROVIDERS,
        *overrides,
        context={
            Settings: settings,
        },
    )


def make_sync_app_container(
    settings: Settings,
    *overrides: Provider,
) -> Container:
    return make_container(
        *_APP_PROVIDERS,
        *overrides,
        context={
            Settings: settings,
        },
    )
