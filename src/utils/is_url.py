from urllib.parse import ParseResult, urlparse


def is_url(file_path: str) -> bool:
    """Проверяет является ли путь к файлу url.

    Args:
        file_path (str): путь к файлу

    Returns:
        bool: является ли файл ссылкой

    """
    parsed: ParseResult = urlparse(file_path)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)
