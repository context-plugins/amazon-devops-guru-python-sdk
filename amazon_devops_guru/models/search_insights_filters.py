from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity_search_insights_filters import SeveritySearchInsightsFiltersOrStr
from .enums.status_search_insights_filters import StatusSearchInsightsFiltersOrStr
from .resource_collection import ResourceCollection, ResourceCollectionDict
from .service_collection import ServiceCollection, ServiceCollectionDict


class SearchInsightsFilters(SdkBaseModel):
    severities: Optional[list[SeveritySearchInsightsFiltersOrStr]] = Field(default=UNSET, alias="Severities")
    """An array of severity values used to search for insights."""

    statuses: Optional[list[StatusSearchInsightsFiltersOrStr]] = Field(default=UNSET, alias="Statuses")
    """An array of status values used to search for insights."""

    resource_collection: Optional[ResourceCollection] = Field(default=UNSET, alias="ResourceCollection")
    service_collection: Optional[ServiceCollection] = Field(default=UNSET, alias="ServiceCollection")


class SearchInsightsFiltersDict(TypedDict):
    severities: NotRequired[list[SeveritySearchInsightsFiltersOrStr]]
    statuses: NotRequired[list[StatusSearchInsightsFiltersOrStr]]
    resource_collection: NotRequired[ResourceCollectionDict]
    service_collection: NotRequired[ServiceCollectionDict]
