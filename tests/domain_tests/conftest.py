import datetime

import pytest

from domain.log import Log


@pytest.fixture
def log() -> Log:
    """Возвращает обьект класса Log."""
    return Log(
        remote_addr="93.180.71.3",
        remote_user="-",
        time_local=datetime.datetime(2015, 5, 17, 8, 5, 23, tzinfo=datetime.UTC),
        request="GET /downloads/product_1 HTTP/1.1",
        status=304,
        body_bytes_sent=0,
        http_referer="-",
        http_user_agent="Debian APT-HTTP/1.3 (0.8.16~exp12ubuntu10.21)",
    )
