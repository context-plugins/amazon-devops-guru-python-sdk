from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSearchInsightsFilters(str, Enum):
    ONGOING = "ONGOING"
    CLOSED = "CLOSED"

    __str__ = str.__str__


StatusSearchInsightsFiltersOrStr: TypeAlias = Annotated[
    StatusSearchInsightsFilters | str, open_enum_validator(StatusSearchInsightsFilters)
]
