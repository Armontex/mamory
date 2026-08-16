from dishka import Provider, Scope, provide  # pyright: ignore[reportUnknownVariableType]

from mamory.modules.knowledge.domain.types import Clock, IDGen
from mamory.utils.clock import utcnow
from mamory.utils.ids import generate_uuid


class UtilsProvider(Provider):
    scope = Scope.APP

    @provide
    def clock(self) -> Clock:
        return utcnow

    @provide
    def id_gen(self) -> IDGen:
        return generate_uuid
