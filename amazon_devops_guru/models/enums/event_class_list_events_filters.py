from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventClassListEventsFilters(str, Enum):
    """The class of the events you want to filter for, such as an infrastructure change, a deployment, or a schema
    change."""

    INFRASTRUCTURE = "INFRASTRUCTURE"
    DEPLOYMENT = "DEPLOYMENT"
    SECURITY_CHANGE = "SECURITY_CHANGE"
    CONFIG_CHANGE = "CONFIG_CHANGE"
    SCHEMA_CHANGE = "SCHEMA_CHANGE"

    __str__ = str.__str__


EventClassListEventsFiltersOrStr: TypeAlias = Annotated[
    EventClassListEventsFilters | str, open_enum_validator(EventClassListEventsFilters)
]
