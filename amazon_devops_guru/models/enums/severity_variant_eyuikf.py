from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityVariantEyuikf(str, Enum):
    """The severity of the insight. For more information, see Understanding insight severities in the Amazon DevOps Guru
    User Guide."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


SeverityVariantEyuikfOrStr: TypeAlias = Annotated[
    SeverityVariantEyuikf | str, open_enum_validator(SeverityVariantEyuikf)
]
