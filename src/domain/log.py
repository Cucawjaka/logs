from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Log:
    """Модель для представления строки лога."""

    remote_addr: str
    remote_user: str
    time_local: datetime
    request: str
    status: int
    body_bytes_sent: int
    http_referer: str
    http_user_agent: str

    def get_resource(self) -> str:
        """Возвращает запрашиваемый в запросе ресурс.

        Returns:
            str: ресурс

        """
        return self.request.split(" ")[1]

    def get_protocol(self) -> str:
        """Возвращает протокол.

        Returns:
            str: протокол

        """
        return self.request.split(" ")[2]
