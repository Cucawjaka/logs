import json
from typing import Any

from application.dto.report import ReportDTO


class JSONRenderer:
    """Класс для сериализации в json."""

    def render(self, report: ReportDTO) -> str:
        """Сериализует статистику в json.

        Args:
            report (ReportDTO): DTO с отчетом

        Returns:
            str: текст для записи в .json файл

        """
        statistics_dict: dict[Any, Any] = {
            "files": report.log_files_paths,
            "totalRequestsCount": report.total_requests_count,
            "responseSizeInBytes": {
                "average": report.average_response_size,
                "max": report.max_response_size,
                "p95": report.percentile_of_response_size,
            },
            "resources": [
                {"resource": k, "totalRequestsCount": v}
                for k, v in report.most_frequently_requested_resources
            ],
            "responseCodes": [
                {"code": k, "totalResponsesCount": v}
                for k, v in report.response_codes_counter.items()
            ],
            "requestsPerDate": [
                {
                    "date": v.date.strftime("%Y-%m-%d"),
                    "weekday": v.weekday.value,
                    "totalRequestsCount": v.total_requests_count,
                    "totalRequestsPercentage": v.total_requests_percentage,
                }
                for v in report.requests_per_date.values()
            ],
            "uniqueProtocols": report.used_protocols,
        }

        return json.dumps(statistics_dict, indent=2)
