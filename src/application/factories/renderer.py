from typing import TYPE_CHECKING

from application.interfaces.base_factory import BaseFactory
from infrastructure.renderers.adoc_renderer import ADOCRenderer
from infrastructure.renderers.json_renderer import JSONRenderer
from infrastructure.renderers.markdown_renderer import MarkdownRenderer

if TYPE_CHECKING:
    from application.interfaces.renderer import IRenderer


class RendererFactory(BaseFactory):
    """Класс-фабрика для создания команд."""

    def __init__(self) -> None:
        self._registry: dict[str, type[IRenderer]] = {
            "json": JSONRenderer,
            "markdown": MarkdownRenderer,
            "adoc": ADOCRenderer,
        }

        self._error_msg: str = "Unsupported output format"
