from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptInStatusKmsServerSideEncryptionIntegrationConfig(str, Enum):
    """Specifies if DevOps Guru is enabled for KMS integration."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


OptInStatusKmsServerSideEncryptionIntegrationConfigOrStr: TypeAlias = Annotated[
    OptInStatusKmsServerSideEncryptionIntegrationConfig | str,
    open_enum_validator(OptInStatusKmsServerSideEncryptionIntegrationConfig),
]
