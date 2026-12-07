from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantHsabys(str, Enum):
    """The status of the anomaly."""

    ONGOING = "ONGOING"
    CLOSED = "CLOSED"

    __str__ = str.__str__


StatusVariantHsabysOrStr: TypeAlias = Annotated[StatusVariantHsabys | str, open_enum_validator(StatusVariantHsabys)]
