from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from uuid import UUID


class SourceType(str, Enum):
    STANDARDS = "standards"
    GOVERNMENT = "government"
    LEGAL = "legal"
    BLOG = "blog"
    NEWS = "news"
    COMMUNITY = "community"
    VIDEO = "video"
    OPEN_SOURCE = "open_source"
    DOCUMENT_ACCESSIBILITY = "document_accessibility"
    RESEARCH = "research"
    VENDOR = "vendor"


class ConnectorType(str, Enum):
    RSS = "rss"
    API = "api"
    SCRAPER = "scraper"
    MANUAL = "manual"


class SourceHealthStatus(str, Enum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    INACTIVE = "inactive"


@dataclass(slots=True)
class Source:
    """Represents a public source where A11yDaily discovers knowledge."""

    id: UUID
    organization_id: UUID
    name: str
    url: str
    source_type: SourceType
    connector_type: ConnectorType
    authority_score: int = 50
    active: bool = True
    refresh_minutes: int = 60
    description: str | None = None
    health_status: SourceHealthStatus = SourceHealthStatus.HEALTHY
    last_attempt_at: datetime | None = None
    last_success_at: datetime | None = None
    consecutive_failures: int = 0
    consecutive_empty_results: int = 0
    last_error: str | None = None
    inactive_reason: str | None = None
    scraper_item_selector: str | None = None
    scraper_title_selector: str | None = None
    scraper_link_selector: str | None = None
