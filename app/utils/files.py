from pathlib import Path


def latest_file(folder: str) -> Path:
    """
    Повертає найновіший json-файл із папки.
    """

    files = sorted(Path(folder).glob("*.json"))

    if not files:
        raise FileNotFoundError(folder)

    return files[-1]
