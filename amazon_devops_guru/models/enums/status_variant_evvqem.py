from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantEvvqem(str, Enum):
    """The status of a reactive insight."""

    ONGOING = "ONGOING"
    CLOSED = "CLOSED"

    __str__ = str.__str__


StatusVariantEvvqemOrStr: TypeAlias = Annotated[StatusVariantEvvqem | str, open_enum_validator(StatusVariantEvvqem)]
