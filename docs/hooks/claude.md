# Hooks Claude Code

Краткий справочник по данным, которые Claude Code передаёт hook-обработчикам.
Актуально на 12 августа 2026 года. Источник: [Claude Code Hooks reference](https://code.claude.com/docs/en/hooks).

## Общий контракт

Command hook получает JSON через `stdin`; HTTP hook получает тот же JSON в теле POST-запроса.
Общие поля: `session_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`.

| Событие | Когда вызывается | Дополнительные поля входного JSON |
|---|---|---|
| `SessionStart` | Новая, возобновлённая, очищенная или сжатая сессия | `source`, `model`, `agent_type?`, `session_title?` |
| `Setup` | Запуск `--init-only`, `--init` или `--maintenance` | `trigger` (`init` или `maintenance`) |
| `InstructionsLoaded` | Загружен `CLAUDE.md` или `.claude/rules/*.md` | `file_path`, `memory_type`, `load_reason`, `globs?`, `trigger_file_path?`, `parent_file_path?` |
| `UserPromptSubmit` | Перед обработкой пользовательского prompt | `prompt` |
| `UserPromptExpansion` | Перед раскрытием slash-команды или MCP prompt | `expansion_type`, `command_name`, `command_args`, `command_source`, `prompt` |
| `MessageDisplay` | Во время вывода текста ответа | `turn_id`, `message_id`, `index`, `final`, `delta` |
| `PreToolUse` | Перед выполнением tool call | `tool_name`, `tool_input`, `tool_use_id` |
| `PermissionRequest` | Перед запросом разрешения у пользователя | `tool_name`, `tool_input`, `permission_suggestions?` |
| `PermissionDenied` | Auto mode отклонил tool call | `tool_name`, `tool_input`, `tool_use_id`, `reason` |
| `PostToolUse` | Tool call завершился успешно | `tool_name`, `tool_input`, `tool_response`, `tool_use_id`, `duration_ms` |
| `PostToolUseFailure` | Выполнение tool call завершилось ошибкой | `tool_name`, `tool_input`, `tool_use_id`, `error`, `is_interrupt`, `duration_ms` |
| `PostToolBatch` | Завершился весь параллельный batch tool calls | `tool_calls[]` с `tool_name`, `tool_input`, `tool_use_id`, `tool_response` |
| `Notification` | Claude Code создал уведомление | `message`, `title?`, `notification_type` |
| `SubagentStart` | Запущен subagent | `agent_id`, `agent_type` |
| `SubagentStop` | Subagent закончил ответ | `agent_id`, `agent_type`, `agent_transcript_path`, `stop_hook_active`, `last_assistant_message`, `background_tasks`, `session_crons` |
| `TaskCreated` | Создаётся задача через `TaskCreate` | `task_id`, `task_subject`, `task_description?`, `teammate_name?`, `team_name?` |
| `TaskCompleted` | Задача помечается завершённой | `task_id`, `task_subject`, `task_description?`, `teammate_name?`, `team_name?` |
| `Stop` | Главный агент закончил ответ | `stop_hook_active`, `last_assistant_message`, `background_tasks`, `session_crons` |
| `StopFailure` | Turn завершился из-за API-ошибки | `error`, `error_details?`, `last_assistant_message?` |
| `TeammateIdle` | Участник agent team собирается перейти в idle | `teammate_name`, `team_name` |
| `ConfigChange` | Изменилась конфигурация Claude Code | `source`, `file_path?` |
| `CwdChanged` | Изменилась рабочая директория | `old_cwd`, `new_cwd` |
| `DirectoryAdded` | Через `/add-dir` или SDK добавлена директория | `directory`, `source` |
| `FileChanged` | Изменился отслеживаемый файл | `file_path`, `event` (`change`, `add`, `unlink`) |
| `WorktreeCreate` | Создаётся изолированный worktree | `name` |
| `WorktreeRemove` | Удаляется worktree | `worktree_path` |
| `PreCompact` | Перед compaction контекста | `trigger`, `custom_instructions` |
| `PostCompact` | После compaction контекста | `trigger`, `compact_summary` |
| `Elicitation` | MCP-сервер запросил ввод пользователя | `mcp_server_name`, `message`, `mode?`, `url?`, `elicitation_id?`, `requested_schema?` |
| `ElicitationResult` | Пользователь ответил на MCP elicitation | `mcp_server_name`, `action`, `mode?`, `elicitation_id?`, `content?` |
| `SessionEnd` | Сессия завершилась | `reason` |

`?` означает необязательное поле. Содержимое `tool_input` и `tool_response` зависит от конкретного инструмента.

## Примеры входного JSON

Полный payload содержит общий envelope и поля конкретного события:

```json
{
  "session_id": "abc123",
  "transcript_path": "/home/user/.claude/projects/demo/session.jsonl",
  "cwd": "/home/user/project",
  "permission_mode": "default",
  "hook_event_name": "UserPromptSubmit",
  "prompt": "Добавь обработчик ошибок"
}
```

В примерах ниже повторяющиеся общие поля опущены, чтобы выделить данные конкретного события.

### `SessionStart`

```json
{
  "hook_event_name": "SessionStart",
  "source": "startup",
  "model": "claude-sonnet-4-6"
}
```

### `Setup`

```json
{
  "hook_event_name": "Setup",
  "trigger": "init"
}
```

### `InstructionsLoaded`

```json
{
  "hook_event_name": "InstructionsLoaded",
  "file_path": "/project/CLAUDE.md",
  "memory_type": "Project",
  "load_reason": "session_start"
}
```

### `UserPromptSubmit`

```json
{
  "hook_event_name": "UserPromptSubmit",
  "prompt": "Исправь тест"
}
```

### `UserPromptExpansion`

```json
{
  "hook_event_name": "UserPromptExpansion",
  "expansion_type": "slash_command",
  "command_name": "review",
  "command_args": "src/",
  "command_source": "project",
  "prompt": "/review src/"
}
```

### `MessageDisplay`

```json
{
  "hook_event_name": "MessageDisplay",
  "turn_id": "turn-1",
  "message_id": "msg-1",
  "index": 0,
  "final": true,
  "delta": "Готово."
}
```

### `PreToolUse`

```json
{
  "hook_event_name": "PreToolUse",
  "tool_name": "Bash",
  "tool_input": {
    "command": "pytest"
  },
  "tool_use_id": "toolu-1"
}
```

### `PermissionRequest`

```json
{
  "hook_event_name": "PermissionRequest",
  "tool_name": "Bash",
  "tool_input": {
    "command": "docker compose up"
  },
  "permission_suggestions": []
}
```

### `PermissionDenied`

```json
{
  "hook_event_name": "PermissionDenied",
  "tool_name": "Bash",
  "tool_input": {
    "command": "rm -rf build"
  },
  "tool_use_id": "toolu-2",
  "reason": "Blocked by classifier"
}
```

### `PostToolUse`

```json
{
  "hook_event_name": "PostToolUse",
  "tool_name": "Write",
  "tool_input": {
    "file_path": "/project/a.py",
    "content": "pass"
  },
  "tool_response": {
    "success": true
  },
  "tool_use_id": "toolu-3",
  "duration_ms": 12
}
```

### `PostToolUseFailure`

```json
{
  "hook_event_name": "PostToolUseFailure",
  "tool_name": "Bash",
  "tool_input": {
    "command": "pytest"
  },
  "tool_use_id": "toolu-4",
  "error": "Exit code 1\n1 failed",
  "is_interrupt": false,
  "duration_ms": 4187
}
```

### `PostToolBatch`

```json
{
  "hook_event_name": "PostToolBatch",
  "tool_calls": [
    {
      "tool_name": "Read",
      "tool_input": {
        "file_path": "/project/a.py"
      },
      "tool_use_id": "toolu-5",
      "tool_response": "1  pass"
    }
  ]
}
```

### `Notification`

```json
{
  "hook_event_name": "Notification",
  "message": "Claude needs your permission",
  "title": "Permission needed",
  "notification_type": "permission_prompt"
}
```

### `SubagentStart`

```json
{
  "hook_event_name": "SubagentStart",
  "agent_id": "agent-1",
  "agent_type": "Explore"
}
```

### `SubagentStop`

```json
{
  "hook_event_name": "SubagentStop",
  "agent_id": "agent-1",
  "agent_type": "Explore",
  "agent_transcript_path": "/tmp/agent.jsonl",
  "stop_hook_active": false,
  "last_assistant_message": "Найдено 3 файла",
  "background_tasks": [],
  "session_crons": []
}
```

### `TaskCreated`

```json
{
  "hook_event_name": "TaskCreated",
  "task_id": "task-1",
  "task_subject": "Добавить авторизацию",
  "task_description": "Login endpoint",
  "teammate_name": "implementer",
  "team_name": "team-1"
}
```

### `TaskCompleted`

```json
{
  "hook_event_name": "TaskCompleted",
  "task_id": "task-1",
  "task_subject": "Добавить авторизацию",
  "task_description": "Login endpoint",
  "teammate_name": "implementer",
  "team_name": "team-1"
}
```

### `Stop`

```json
{
  "hook_event_name": "Stop",
  "stop_hook_active": false,
  "last_assistant_message": "Задача завершена",
  "background_tasks": [],
  "session_crons": []
}
```

### `StopFailure`

```json
{
  "hook_event_name": "StopFailure",
  "error": "rate_limit",
  "error_details": "Retry later",
  "last_assistant_message": "API Error: Rate limit reached"
}
```

### `TeammateIdle`

```json
{
  "hook_event_name": "TeammateIdle",
  "teammate_name": "researcher",
  "team_name": "team-1"
}
```

### `ConfigChange`

```json
{
  "hook_event_name": "ConfigChange",
  "source": "project_settings",
  "file_path": "/project/.claude/settings.json"
}
```

### `CwdChanged`

```json
{
  "hook_event_name": "CwdChanged",
  "old_cwd": "/project",
  "new_cwd": "/project/src"
}
```

### `DirectoryAdded`

```json
{
  "hook_event_name": "DirectoryAdded",
  "directory": "/home/user/other-repo",
  "source": "slash_command"
}
```

### `FileChanged`

```json
{
  "hook_event_name": "FileChanged",
  "file_path": "/project/.envrc",
  "event": "change"
}
```

### `WorktreeCreate`

```json
{
  "hook_event_name": "WorktreeCreate",
  "name": "feature-auth"
}
```

### `WorktreeRemove`

```json
{
  "hook_event_name": "WorktreeRemove",
  "worktree_path": "/project/.claude/worktrees/feature-auth"
}
```

### `PreCompact`

```json
{
  "hook_event_name": "PreCompact",
  "trigger": "manual",
  "custom_instructions": "Сохрани решения"
}
```

### `PostCompact`

```json
{
  "hook_event_name": "PostCompact",
  "trigger": "manual",
  "compact_summary": "Краткое содержание сессии"
}
```

### `Elicitation`

```json
{
  "hook_event_name": "Elicitation",
  "mcp_server_name": "github",
  "message": "Выберите репозиторий",
  "mode": "form",
  "elicitation_id": "elicit-1",
  "requested_schema": {
    "type": "object"
  }
}
```

### `ElicitationResult`

```json
{
  "hook_event_name": "ElicitationResult",
  "mcp_server_name": "github",
  "action": "accept",
  "mode": "form",
  "elicitation_id": "elicit-1",
  "content": {
    "repository": "org/repo"
  }
}
```

### `SessionEnd`

```json
{
  "hook_event_name": "SessionEnd",
  "reason": "prompt_input_exit"
}
```

## Ответ hook-обработчика

- Exit `0` — успех; структурированный результат передаётся JSON-объектом через `stdout`.
- Exit `2` — блокировка там, где событие допускает её; причина передаётся через `stderr`.
- Общие JSON-поля: `continue`, `stopReason`, `suppressOutput`, `systemMessage`.
- Специальные результаты передаются в `hookSpecificOutput`: например, `additionalContext`, `permissionDecision`, `updatedInput`, `updatedToolOutput`, `retry`, `displayContent` или результат MCP elicitation.
- `WorktreeCreate` возвращает путь созданного worktree.
