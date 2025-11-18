from application.dto.report import ReportDTO


class MarkdownRenderer:
    """Класс для сериализации в markdown."""

    def render(self, report: ReportDTO) -> str:
        """Сериализует статистику в Markdown.

        Args:
            report (ReportDTO): DTO с отчетом

        Returns:
            str: текст для записи в .md файл

        """
        markdown_lines: list[str] = (
            self._render_common_statistics(report)
            + self._render_resources_statistics(report)
            + self._render_response_codes_statistics(report)
            + self._render_daily_statistics(report)
            + self._render_user_protocols_statistics(report)
        )

        return "\n".join(markdown_lines)

    def _render_user_protocols_statistics(self, report: ReportDTO) -> list[str]:
        markdown_lines: list[str] = []

        markdown_lines.append("\n#### Уникальные протоколы\n")
        markdown_lines.extend(f"- {protocol}" for protocol in report.used_protocols)

        return markdown_lines

    def _render_common_statistics(self, report: ReportDTO) -> list[str]:
        markdown_lines: list[str] = []

        markdown_lines.append("#### Общая информация\n")
        markdown_lines.append("|        Метрика        |     Значение |")
        markdown_lines.append("| :-------------------: | -----------: |")

        markdown_lines.append(
            f"|       Файл(-ы)        |`{report.log_files_paths[0]:>12}`|"
        )
        markdown_lines.extend(
            f"|                       |`{path:>12}`|"
            for path in report.log_files_paths[1:]
        )
        markdown_lines.append(
            f"|  Количество запросов  |{f'{report.total_requests_count:_}':>14}|"
        )
        markdown_lines.append(
            f"| Средний размер ответа |{report.average_response_size:>12}b |"
        )
        markdown_lines.append(
            f"|  Макс. размер ответа  |{report.max_response_size:>12}b |"
        )
        markdown_lines.append(
            f"|  95p размера ответа   |{report.percentile_of_response_size:>12}b |"
        )

        return markdown_lines

    def _render_resources_statistics(self, report: ReportDTO) -> list[str]:
        markdown_lines: list[str] = []

        markdown_lines.append("\n#### Запрашиваемые ресурсы\n")
        markdown_lines.append("|     Ресурс      | Количество |")
        markdown_lines.append("| :-------------: | ---------: |")
        for (
            resource,
            total_requests_count,
        ) in report.most_frequently_requested_resources:
            markdown_lines.append(f"|{resource:^17}|{f'{total_requests_count:_}':>12}|")

        return markdown_lines

    def _render_response_codes_statistics(self, report: ReportDTO) -> list[str]:
        markdown_lines: list[str] = []
        markdown_lines.append("\n#### Коды ответа\n")
        markdown_lines.append("| Код | Количество |")
        markdown_lines.append("| :-: | ---------: |")
        for code, total_response_count in report.response_codes_counter.items():
            markdown_lines.append(f"|{code:^5}|{f'{total_response_count:_}':>12}|")

        return markdown_lines

    def _render_daily_statistics(self, report: ReportDTO) -> list[str]:
        markdown_lines: list[str] = []

        markdown_lines.append("\n#### Дневная статистика\n")
        markdown_lines.append(
            "|    Дата     | День недели | Количество | Процент от общего |"
        )
        markdown_lines.append(
            "| :---------: | :---------: | ---------: | ----------------: |"
        )

        markdown_lines.extend(
            (
                f"|{daily_request.date.strftime('%d.%m.%Y'):^13}"
                f"|{daily_request.weekday:^13}"
                f"|{f'{daily_request.total_requests_count:_}':>12}"
                f"|{daily_request.total_requests_percentage}\\%"
            )
            for daily_request in report.requests_per_date.values()
        )

        return markdown_lines
