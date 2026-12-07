from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeveritySearchOrganizationInsightsFilters(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


SeveritySearchOrganizationInsightsFiltersOrStr: TypeAlias = Annotated[
    SeveritySearchOrganizationInsightsFilters | str, open_enum_validator(SeveritySearchOrganizationInsightsFilters)
]
