from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeInsightsSearchRequest(str, Enum):
    """The type of insights you are searching for (REACTIVE or PROACTIVE)."""

    REACTIVE = "REACTIVE"
    PROACTIVE = "PROACTIVE"

    __str__ = str.__str__


TypeInsightsSearchRequestOrStr: TypeAlias = Annotated[
    TypeInsightsSearchRequest | str, open_enum_validator(TypeInsightsSearchRequest)
]
