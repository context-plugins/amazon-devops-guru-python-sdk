from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity_search_organization_insights_filters import SeveritySearchOrganizationInsightsFiltersOrStr
from .enums.status_search_organization_insights_filters import StatusSearchOrganizationInsightsFiltersOrStr
from .resource_collection import ResourceCollection, ResourceCollectionDict
from .service_collection_amazon_dev_ops_guru_organization_api import (
    ServiceCollectionAmazonDevOpsGuruOrganizationApi,
    ServiceCollectionAmazonDevOpsGuruOrganizationApiDict,
)


class SearchOrganizationInsightsFilters(SdkBaseModel):
    severities: Optional[list[SeveritySearchOrganizationInsightsFiltersOrStr]] = Field(
        default=UNSET, alias="Severities"
    )
    """An array of severity values used to search for insights."""

    statuses: Optional[list[StatusSearchOrganizationInsightsFiltersOrStr]] = Field(default=UNSET, alias="Statuses")
    """An array of status values used to search for insights."""

    resource_collection: Optional[ResourceCollection] = Field(default=UNSET, alias="ResourceCollection")
    service_collection: Optional[ServiceCollectionAmazonDevOpsGuruOrganizationApi] = Field(
        default=UNSET, alias="ServiceCollection"
    )


class SearchOrganizationInsightsFiltersDict(TypedDict):
    severities: NotRequired[list[SeveritySearchOrganizationInsightsFiltersOrStr]]
    statuses: NotRequired[list[StatusSearchOrganizationInsightsFiltersOrStr]]
    resource_collection: NotRequired[ResourceCollectionDict]
    service_collection: NotRequired[ServiceCollectionAmazonDevOpsGuruOrganizationApiDict]
