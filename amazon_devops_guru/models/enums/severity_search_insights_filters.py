from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeveritySearchInsightsFilters(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


SeveritySearchInsightsFiltersOrStr: TypeAlias = Annotated[
    SeveritySearchInsightsFilters | str, open_enum_validator(SeveritySearchInsightsFilters)
]
