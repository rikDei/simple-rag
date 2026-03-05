import logging
import pkgutil
from importlib import import_module
from typing import Type

from langchain.tools import BaseTool

TOOL_PACKAGE_PREFIXE = "tool_"

logger = logging.getLogger(__name__)


def _is_tool_package(fullname: str) -> bool:
    """Ritorna True se 'fullname' rappresenta un sotto-pacchetto tool_*.

    Args:
        fullname (str): Nome intero del modulo.
        ispkg (bool): Booleano estratto da pkgutils, se impostato a False, la funzione ritorna subito.

    Returns:
        bool: Booleano se il modulo va considerato per l'import del tool.
    """
    last = fullname.rsplit(".", 1)[-1]
    return last.startswith(TOOL_PACKAGE_PREFIXE)


def _find_tool_classes(module) -> list[Type[BaseTool]]:
    """Trova le classi dei tool in un modulo, seguendo le convenzioni.

    Args:
        module (module): Modulo Python.

    Returns:
        list[Type[BaseTool]]: Lista dei tool
    """
    classes: list[Type[BaseTool]] = []
    tool_names = [key for key in module.__dict__ if key.startswith("tool_")]
    for tool_name in tool_names:
        classes.append(module.__dict__[tool_name])

    return classes


def _discover_eager() -> list[Type[BaseTool]]:
    """Importa subito i sotto-pacchetti e restituisce le classi scoperte.

    Returns:
        list[Type[BaseTool]]: Lista dei tool.
    """
    discovered: list[Type[BaseTool]] = []
    for _finder, name, _ in pkgutil.iter_modules(__path__, prefix=__name__ + "."):
        if not _is_tool_package(name):
            continue
        try:
            module = import_module(name)
        except Exception as exc:
            logger.info(f"Impossibile importare {name}: {exc}")
            continue
        discovered.extend(_find_tool_classes(module))
    return discovered


TOOLS: list[Type[BaseTool]] = _discover_eager()
