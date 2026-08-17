# MAMORY

[Русская версия](docs/readmes/README.ru.md)

MAMORY is a local memory layer for AI coding agents. It captures useful signals from agent
conversations and lifecycle events so they can become durable, relevant knowledge instead of
being lost between sessions.

## Why

Static instruction files are useful, but they do not learn from corrections, decisions, or
changing project context. Agents repeatedly forget preferences, repeat failed approaches, and
consume context on information that is no longer relevant.

MAMORY is designed to keep this knowledge outside the agent and return only a small, relevant
context when it is needed.

## How it works

Agent hooks send lifecycle events to a local service. MAMORY stores the original events as
evidence for a pipeline built around observations, knowledge, and contextual recall.

The current implementation focuses on:

- Claude Code and Codex hook ingestion;
- user prompts, agent responses, and compaction lifecycle events;
- local persistence with SQLite;
- a small CLI-managed local API.

MAMORY is experimental and under active development. Knowledge extraction, lifecycle management,
retrieval, and context injection are the next layers of the system.
