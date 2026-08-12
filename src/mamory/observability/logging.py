"""structlog wired through stdlib logging.

Our structlog calls and the third-party stdlib loggers (uvicorn, aiokafka,
sqlalchemy) flow through ONE ProcessorFormatter pipeline, so every line gets the
same shape, timestamps and renderer — a JSON log stream with a few stray
plaintext uvicorn lines in it is a log stream no collector can parse.

The metrics processor sits in the same chain: see observability/metrics.py for
why a counter is fed by a log call rather than by an import in the emitting
layer.
"""

import logging
import sys

import structlog
from structlog.typing import Processor

from mamory.config.logging import LogFormat
from mamory.config.settings import Settings

_NOISY_LOGGERS: dict[str, int] = {}


def setup_logging(settings: Settings) -> None:
    timestamper = structlog.processors.TimeStamper(fmt="iso", utc=True)

    shared_processors: list[Processor] = [
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.ExtraAdder(),
        timestamper,
        structlog.processors.StackInfoRenderer(),
    ]

    renderer: Processor = (
        structlog.dev.ConsoleRenderer()
        if settings.logging.log_format == LogFormat.CONSOLE
        else structlog.processors.JSONRenderer()
    )
    if settings.logging.log_format == LogFormat.JSON:
        shared_processors.append(structlog.processors.format_exc_info)

    structlog.configure(
        processors=[
            *shared_processors,
            structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )

    formatter = structlog.stdlib.ProcessorFormatter(
        foreign_pre_chain=shared_processors,
        processors=[structlog.stdlib.ProcessorFormatter.remove_processors_meta, renderer],
    )
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.setLevel(settings.logging.log_level)

    for name, level in _NOISY_LOGGERS.items():
        logging.getLogger(name).setLevel(level)
