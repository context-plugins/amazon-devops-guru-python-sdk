from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReactiveInsightSummary(str, Enum):
    """The status of a reactive insight."""

    ONGOING = "ONGOING"
    CLOSED = "CLOSED"

    __str__ = str.__str__


StatusReactiveInsightSummaryOrStr: TypeAlias = Annotated[
    StatusReactiveInsightSummary | str, open_enum_validator(StatusReactiveInsightSummary)
]
