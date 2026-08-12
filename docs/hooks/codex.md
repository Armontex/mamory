# Hooks Codex

Краткий справочник по данным, которые Codex передаёт command hook-обработчикам.
Актуально на 12 августа 2026 года. Источник: [OpenAI Docs — Codex Hooks](https://learn.chatgpt.com/docs/hooks).

## Общий контракт

Hook получает один JSON-объект через `stdin`. Общие поля: `session_id`, `transcript_path`,
`cwd`, `hook_event_name`, `model`. Turn-события также содержат `turn_id`; большинство событий
agent loop — `permission_mode`.

| Событие | Когда вызывается | Дополнительные поля входного JSON |
|---|---|---|
| `SessionStart` | Новая, возобновлённая, очищенная или сжатая сессия | `source` (`startup`, `resume`, `clear`, `compact`) |
| `SessionEnd` | Завершился главный thread | `reason` (сейчас всегда `other`) |
| `SubagentStart` | Запущен subagent | `turn_id`, `agent_id`, `agent_type`, `permission_mode` |
| `PreToolUse` | Перед локальным tool call | `turn_id`, `tool_name`, `tool_use_id`, `tool_input`, `permission_mode` |
| `PermissionRequest` | Codex собирается запросить approval | `turn_id`, `tool_name`, `tool_input`, `tool_input.description?`, `permission_mode` |
| `PostToolUse` | Локальный tool call вернул результат | `turn_id`, `tool_name`, `tool_use_id`, `tool_input`, `tool_response`, `permission_mode` |
| `PreCompact` | Перед compaction контекста | `turn_id`, `trigger` (`manual` или `auto`) |
| `PostCompact` | После compaction контекста | `turn_id`, `trigger` (`manual` или `auto`) |
| `UserPromptSubmit` | Перед передачей пользовательского prompt модели | `turn_id`, `prompt`, `permission_mode` |
| `SubagentStop` | Subagent закончил ответ | `turn_id`, `agent_id`, `agent_type`, `agent_transcript_path`, `stop_hook_active`, `last_assistant_message`, `permission_mode` |
| `Stop` | Главный агент закончил ответ | `turn_id`, `stop_hook_active`, `last_assistant_message`, `permission_mode` |

`?` означает необязательное поле. `tool_input` и `tool_response` зависят от конкретного инструмента.
Hosted tools, например Web Search, не проходят через `PreToolUse` и `PostToolUse`.

## Примеры входного JSON

Полный payload содержит общий envelope и поля конкретного события:

```json
{
  "session_id": "thr_123",
  "transcript_path": "/home/user/.codex/session.jsonl",
  "cwd": "/home/user/project",
  "hook_event_name": "UserPromptSubmit",
  "model": "gpt-5.6-sol",
  "turn_id": "turn-1",
  "permission_mode": "default",
  "prompt": "Добавь обработчик ошибок"
}
```

В примерах ниже повторяющиеся общие поля опущены, чтобы выделить данные конкретного события.

### `SessionStart`

```json
{
  "hook_event_name": "SessionStart",
  "source": "startup"
}
```

### `SessionEnd`

```json
{
  "hook_event_name": "SessionEnd",
  "reason": "other"
}
```

### `SubagentStart`

```json
{
  "hook_event_name": "SubagentStart",
  "turn_id": "turn-1",
  "agent_id": "agent-1",
  "agent_type": "explorer",
  "permission_mode": "default"
}
```

### `PreToolUse`

```json
{
  "hook_event_name": "PreToolUse",
  "turn_id": "turn-1",
  "tool_name": "Bash",
  "tool_use_id": "call-1",
  "tool_input": {
    "command": "pytest"
  },
  "permission_mode": "default"
}
```

### `PermissionRequest`

```json
{
  "hook_event_name": "PermissionRequest",
  "turn_id": "turn-1",
  "tool_name": "Bash",
  "tool_input": {
    "command": "docker compose up",
    "description": "Start services"
  },
  "permission_mode": "default"
}
```

### `PostToolUse`

```json
{
  "hook_event_name": "PostToolUse",
  "turn_id": "turn-1",
  "tool_name": "Bash",
  "tool_use_id": "call-1",
  "tool_input": {
    "command": "pytest"
  },
  "tool_response": "2 passed",
  "permission_mode": "default"
}
```

### `PreCompact`

```json
{
  "hook_event_name": "PreCompact",
  "turn_id": "turn-1",
  "trigger": "auto"
}
```

### `PostCompact`

```json
{
  "hook_event_name": "PostCompact",
  "turn_id": "turn-1",
  "trigger": "auto"
}
```

### `UserPromptSubmit`

```json
{
  "hook_event_name": "UserPromptSubmit",
  "turn_id": "turn-1",
  "prompt": "Исправь тест",
  "permission_mode": "default"
}
```

### `SubagentStop`

```json
{
  "hook_event_name": "SubagentStop",
  "turn_id": "turn-1",
  "agent_id": "agent-1",
  "agent_type": "explorer",
  "agent_transcript_path": "/tmp/agent.jsonl",
  "stop_hook_active": false,
  "last_assistant_message": "Найдено 3 файла",
  "permission_mode": "default"
}
```

### `Stop`

```json
{
  "hook_event_name": "Stop",
  "turn_id": "turn-1",
  "stop_hook_active": false,
  "last_assistant_message": "Задача завершена",
  "permission_mode": "default"
}
```

## Ответ hook-обработчика

- Exit `0` без вывода — успех, выполнение продолжается.
- Exit `2` с причиной в `stderr` — блокировка или обратная связь, если событие это поддерживает.
- Общие JSON-поля: `continue`, `stopReason`, `systemMessage`; `suppressOutput` распознаётся, но реализован не для всех событий.
- `SessionStart`, `SubagentStart` и `UserPromptSubmit` могут вернуть `hookSpecificOutput.additionalContext`.
- `PreToolUse` может вернуть `permissionDecision`, `permissionDecisionReason`, `updatedInput` и `additionalContext`.
- `PermissionRequest` может вернуть решение `allow` или `deny`.
- `PostToolUse` может вернуть `additionalContext`, `decision: "block"` или `continue: false`; уже выполненное действие это не отменяет.
- `Stop` и `SubagentStop` могут вернуть `decision: "block"`, чтобы Codex продолжил работу.
