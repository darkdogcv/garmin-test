from pathlib import Path


def latest_file(folder: str) -> Path:
    """
    Повертає найновіший json-файл із папки.
    """

    files = sorted(Path(folder).glob("*.json"))

    if not files:
        raise FileNotFoundError(folder)

    return files[-1]


def iter_files(folder: str):
    """
    Повертає всі json-файли у хронологічному порядку.
    """

    files = sorted(Path(folder).glob("*.json"))

    if not files:
        raise FileNotFoundError(folder)

    yield from files
