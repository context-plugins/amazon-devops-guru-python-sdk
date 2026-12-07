from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptInStatusVariantIpftxv(str, Enum):
    """Specifies if DevOps Guru is configured to perform log anomaly detection on CloudWatch log groups."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


OptInStatusVariantIpftxvOrStr: TypeAlias = Annotated[
    OptInStatusVariantIpftxv | str, open_enum_validator(OptInStatusVariantIpftxv)
]
