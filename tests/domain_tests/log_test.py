from domain.log import Log


def test_get_resource(log: Log) -> None:
    """Проверяет получение ресурса из лога."""
    assert log.get_resource() == "/downloads/product_1"


def test_get_protocol(log: Log) -> None:
    """Проверяет получение протокола из лога."""
    assert log.get_protocol() == "HTTP/1.1"
