from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReactiveAnomalySummary(str, Enum):
    """The status of the reactive anomaly."""

    ONGOING = "ONGOING"
    CLOSED = "CLOSED"

    __str__ = str.__str__


StatusReactiveAnomalySummaryOrStr: TypeAlias = Annotated[
    StatusReactiveAnomalySummary | str, open_enum_validator(StatusReactiveAnomalySummary)
]
