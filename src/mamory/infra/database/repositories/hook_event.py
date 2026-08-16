from sqlalchemy.dialects.sqlite import insert

from mamory.infra.database.mappers import payload_to_data
from mamory.infra.database.models.hook_event import HookEventModel
from mamory.infra.database.repositories.base import BaseRepository
from mamory.infra.database.types.model_values import HookEventModelValues
from mamory.modules.knowledge.domain.entities.hook_event import HookEvent


class HookEventRepository(BaseRepository):
    async def add_if_absent(self, entity: HookEvent) -> bool:
        model_values = self._map_entity_to_values(entity)

        stmt = (
            insert(HookEventModel)
            .values(**model_values)
            .on_conflict_do_nothing(
                index_elements=[
                    HookEventModel.source,
                    HookEventModel.prompt_id,
                    HookEventModel.hook_event_name,
                ]
            )
            .returning(HookEventModel.prompt_id)
        )

        result = await self._session.execute(stmt)
        return result.scalar_one_or_none() is not None

    @classmethod
    def _map_entity_to_values(cls, entity: HookEvent) -> HookEventModelValues:
        return {
            "source": entity.source,
            "session_id": entity.session_id,
            "prompt_id": entity.prompt_id,
            "transcript_path": entity.transcript_path,
            "cwd": entity.cwd,
            "hook_event_name": entity.hook_event_name,
            "payload": payload_to_data(entity.payload),
            "ingested_at": entity.ingested_at,
            "processed_at": entity.processed_at,
        }
