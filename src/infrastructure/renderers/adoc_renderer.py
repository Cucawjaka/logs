from application.dto.report import ReportDTO


class ADOCRenderer:
    """Класс для сериализации в adoc."""

    def render(self, report: ReportDTO) -> str:
        """Сериализует статистику в adoc.

        Args:
            report (ReportDTO): DTO с отчетом

        Returns:
            str: текст для записи в .ad файл

        """
        adoc_lines: list[str] = (
            self._render_common_statistics(report)
            + self._render_resources_statistics(report)
            + self._render_response_codes_statistics(report)
            + self._render_daily_statistics(report)
            + self._render_user_protocols_statistics(report)
        )

        return "\n".join(adoc_lines)

    def _render_user_protocols_statistics(self, report: ReportDTO) -> list[str]:
        adoc_lines: list[str] = []

        adoc_lines.append("\n#### Уникальные протоколы\n")
        adoc_lines.extend(f"- {protocol}" for protocol in report.used_protocols)

        return adoc_lines

    def _render_common_statistics(self, report: ReportDTO) -> list[str]:
        adoc_lines: list[str] = []

        adoc_lines.append("#### Общая информация\n")
        adoc_lines.append('[cols="^1,>1"]')
        adoc_lines.append("|====")
        adoc_lines.append("|Метрика |Значение")

        adoc_lines.append(
            "|Файл(-ы)\n|"
            + " pass:[<br>] ".join(f"`{path}`" for path in report.log_files_paths)
        )

        adoc_lines.append(f"|Количество запросов\n|{report.total_requests_count:_}")
        adoc_lines.append(f"|Средний размер ответа\n|{report.average_response_size}b")
        adoc_lines.append(f"|Макс. размер ответа\n|{report.max_response_size:>12}b")
        adoc_lines.append(
            f"|95p размера ответа\n|{report.percentile_of_response_size:>12}b"
        )
        adoc_lines.append("|====")

        return adoc_lines

    def _render_resources_statistics(self, report: ReportDTO) -> list[str]:
        adoc_lines: list[str] = []

        adoc_lines.append("\n#### Запрашиваемые ресурсы\n")
        adoc_lines.append('[cols="^1,>1"]')
        adoc_lines.append("|====")
        adoc_lines.append("|Ресурс |Количество")
        for (
            resource,
            total_requests_count,
        ) in report.most_frequently_requested_resources:
            adoc_lines.append(f"|{resource}\n|{total_requests_count:_}")
        adoc_lines.append("|====")

        return adoc_lines

    def _render_response_codes_statistics(self, report: ReportDTO) -> list[str]:
        adoc_lines: list[str] = []
        adoc_lines.append("\n#### Коды ответа\n")
        adoc_lines.append('[cols="^1,>1"]')
        adoc_lines.append("|====")
        adoc_lines.append("| Код |Количество")
        for code, total_response_count in report.response_codes_counter.items():
            adoc_lines.append(f"|{code}\n|{total_response_count:_}")
        adoc_lines.append("|====")

        return adoc_lines

    def _render_daily_statistics(self, report: ReportDTO) -> list[str]:
        adoc_lines: list[str] = []

        adoc_lines.append("\n#### Дневная статистика\n")
        adoc_lines.append('[cols="^1,^1,>1,>1"]')
        adoc_lines.append("|====")
        adoc_lines.append("|Дата |День недели |Количество |Процент от общего")

        adoc_lines.extend(
            (
                f"|{daily_request.date.strftime('%d.%m.%Y')}"
                f"|{daily_request.weekday}"
                f"|{daily_request.total_requests_count:_}"
                f"|{daily_request.total_requests_percentage}%"
            )
            for daily_request in report.requests_per_date.values()
        )

        adoc_lines.append("|====")

        return adoc_lines
