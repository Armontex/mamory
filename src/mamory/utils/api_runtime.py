import os
from pathlib import Path

from platformdirs import user_runtime_path

API_HOST = "127.0.0.1"


def publish_api_base_url(port: int) -> Path:
    runtime_file = api_base_url_path()
    runtime_file.parent.mkdir(parents=True, exist_ok=True)

    temporary_file = runtime_file.with_name(f".{runtime_file.name}.{os.getpid()}.tmp")
    temporary_file.write_text(f"http://{API_HOST}:{port}\n", encoding="utf-8")
    temporary_file.chmod(0o600)
    temporary_file.replace(runtime_file)
    return runtime_file


def remove_api_base_url(runtime_file: Path) -> None:
    runtime_file.unlink(missing_ok=True)


def api_base_url_path() -> Path:
    return (
        user_runtime_path(
            appname="mamory",
            appauthor=False,
        )
        / "api-url"
    )
