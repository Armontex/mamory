from pathlib import Path

from platformdirs import user_data_path


def data_dir_path() -> Path:
    return user_data_path(
        appname="mamory",
        appauthor=False,
    )
