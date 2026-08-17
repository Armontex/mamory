from enum import StrEnum


class HookEventName(StrEnum):
    USER_PROMPT_SUBMIT = "UserPromptSubmit"
    STOP = "Stop"


class ObservationKind(StrEnum):
    CONVERSATION_TURN = "conversation_turn"  # запрос пользователя и итоговый ответ;


#   TOOL_EXECUTION — вызов инструмента и его результат;
#   TASK_OUTCOME — длительная задача и её завершение/ошибка;
#   USER_FEEDBACK — отдельная явная реакция или исправление пользователя.


class HookSource(StrEnum):
    CLAUDE = "claude"
    CODEX = "codex"
