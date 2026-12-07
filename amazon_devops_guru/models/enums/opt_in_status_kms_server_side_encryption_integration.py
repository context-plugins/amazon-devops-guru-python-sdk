from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptInStatusKmsServerSideEncryptionIntegration(str, Enum):
    """Specifies if DevOps Guru is enabled for customer managed keys."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


OptInStatusKmsServerSideEncryptionIntegrationOrStr: TypeAlias = Annotated[
    OptInStatusKmsServerSideEncryptionIntegration | str,
    open_enum_validator(OptInStatusKmsServerSideEncryptionIntegration),
]
