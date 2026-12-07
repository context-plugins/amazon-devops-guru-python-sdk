from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeOrganizationInsightsSearchRequest(str, Enum):
    """The type of insights you are searching for (REACTIVE or PROACTIVE)."""

    REACTIVE = "REACTIVE"
    PROACTIVE = "PROACTIVE"

    __str__ = str.__str__


TypeOrganizationInsightsSearchRequestOrStr: TypeAlias = Annotated[
    TypeOrganizationInsightsSearchRequest | str, open_enum_validator(TypeOrganizationInsightsSearchRequest)
]
