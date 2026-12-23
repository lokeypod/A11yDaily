from datetime import UTC, datetime
from uuid import uuid4

from app.database import seed as seed_module
from app.domain.organization import Organization
from app.domain.source import (
    ConnectorType,
    Source,
    SourceHealthStatus,
    SourceType,
)


class FakeOrganizationRepository:
    def __init__(self) -> None:
        self._organizations: list[Organization] = []

    def get_by_name(self, name: str) -> Organization | None:
        return next(
            (
                organization
                for organization in self._organizations
                if organization.name == name
            ),
            None,
        )

    def save(self, organization: Organization) -> Organization:
        self._organizations.append(organization)
        return organization


class FakeSourceRepository:
    existing_source: Source | None = None
    updated_source: Source | None = None

    def get_by_organization_id_and_name(
        self,
        organization_id,
        name,
    ) -> Source | None:
        source = type(self).existing_source

        if source is None:
            return None

        if source.organization_id == organization_id and source.name == name:
            return source

        return None

    def save(self, source: Source) -> Source:
        type(self).existing_source = source
        return source

    def update(self, source: Source) -> Source:
        type(self).updated_source = source
        type(self).existing_source = source
        return source

    def get_all(self) -> list[Source]:
        source = type(self).existing_source

        if source is None:
            return []

        return [source]


class FakeSession:
    def close(self) -> None:
        pass


def test_seed_updates_existing_source_when_registry_url_changes(
    monkeypatch,
) -> None:
    organization_id = uuid4()

    organization = Organization(
        id=organization_id,
        name="W3C",
        website="https://www.w3.org",
    )

    existing_source = Source(
        id=uuid4(),
        organization_id=organization_id,
        name="WAI News",
        url="https://www.w3.org/WAI/news/",
        source_type=SourceType.STANDARDS,
        connector_type=ConnectorType.RSS,
        active=False,
        inactive_reason="Previous feed URL no longer available.",
        health_status=SourceHealthStatus.DEGRADED,
        last_attempt_at=datetime(2026, 11, 24, 12, 0, tzinfo=UTC),
        last_success_at=datetime(2026, 11, 23, 12, 0, tzinfo=UTC),
        consecutive_failures=3,
        consecutive_empty_results=2,
        last_error="HTTP 404 Not Found",
    )

    FakeSourceRepository.existing_source = existing_source
    FakeSourceRepository.updated_source = None

    def create_fake_organization_repository(session):
        del session
        return FakeOrganizationRepository()

    def create_fake_source_repository(session):
        del session
        return FakeSourceRepository()

    def fake_create_organizations(entries):
        del entries

        return (
            [organization],
            {"w3c": organization},
        )

    def fake_create_sources(
        entries,
        organizations_by_slug,
    ):
        del entries
        del organizations_by_slug

        return [
            Source(
                id=uuid4(),
                organization_id=organization_id,
                name="WAI News",
                url="https://www.w3.org/WAI/feed.xml",
                source_type=SourceType.STANDARDS,
                connector_type=ConnectorType.RSS,
                active=True,
            )
        ]

    monkeypatch.setattr(
        seed_module,
        "SessionLocal",
        lambda: FakeSession(),
    )

    monkeypatch.setattr(
        seed_module,
        "SqlAlchemyOrganizationRepository",
        create_fake_organization_repository,
    )

    monkeypatch.setattr(
        seed_module,
        "SqlAlchemySourceRepository",
        create_fake_source_repository,
    )

    monkeypatch.setattr(
        seed_module,
        "load_organizations",
        lambda: [
            {
                "slug": "w3c",
                "name": "W3C",
                "website": "https://www.w3.org",
            }
        ],
    )

    monkeypatch.setattr(
        seed_module,
        "create_organizations",
        fake_create_organizations,
    )

    monkeypatch.setattr(
        seed_module,
        "load_sources",
        lambda: [
            {
                "organization": "w3c",
                "name": "WAI News",
                "url": "https://www.w3.org/WAI/feed.xml",
                "source_type": "standards",
                "connector_type": "rss",
                "active": True,
            }
        ],
    )

    monkeypatch.setattr(
        seed_module,
        "create_sources",
        fake_create_sources,
    )

    seed_module.seed()

    updated = FakeSourceRepository.updated_source

    assert updated is not None
    assert updated.id == existing_source.id
    assert updated.url == "https://www.w3.org/WAI/feed.xml"
    assert updated.active is True
    assert updated.inactive_reason is None
    assert updated.last_attempt_at == existing_source.last_attempt_at
    assert updated.last_success_at == existing_source.last_success_at
    assert updated.consecutive_failures == 3
    assert updated.consecutive_empty_results == 2
    assert updated.last_error == existing_source.last_error
    assert updated.health_status == SourceHealthStatus.DEGRADED

def test_seed_deactivates_removed_source_without_losing_telemetry(
    monkeypatch,
) -> None:
    existing_source = Source(
        id=uuid4(),
        organization_id=uuid4(),
        name="Removed Source",
        url="https://example.com/feed.xml",
        source_type=SourceType.NEWS,
        connector_type=ConnectorType.RSS,
        active=True,
        health_status=SourceHealthStatus.DEGRADED,
        last_attempt_at=datetime(2026, 11, 24, 12, 0, tzinfo=UTC),
        last_success_at=datetime(2026, 11, 23, 12, 0, tzinfo=UTC),
        consecutive_failures=3,
        consecutive_empty_results=2,
        last_error="HTTP 503 Service Unavailable",
    )

    monkeypatch.setattr(
        FakeSourceRepository,
        "existing_source",
        existing_source,
    )

    monkeypatch.setattr(
        FakeSourceRepository,
        "updated_source",
        None,
    )

    monkeypatch.setattr(
        seed_module,
        "SessionLocal",
        lambda: FakeSession(),
    )

    monkeypatch.setattr(
        seed_module,
        "SqlAlchemyOrganizationRepository",
        lambda session: FakeOrganizationRepository(),
    )

    monkeypatch.setattr(
        seed_module,
        "SqlAlchemySourceRepository",
        lambda session: FakeSourceRepository(),
    )

    monkeypatch.setattr(
        seed_module,
        "load_organizations",
        lambda: [],
    )

    monkeypatch.setattr(
        seed_module,
        "load_sources",
        lambda: [],
    )

    seed_module.seed()

    updated = FakeSourceRepository.updated_source

    assert updated is not None
    assert updated.id == existing_source.id
    assert updated.active is False
    assert updated.inactive_reason == "Source removed from the registry."
    assert updated.health_status == existing_source.health_status
    assert updated.last_attempt_at == existing_source.last_attempt_at
    assert updated.last_success_at == existing_source.last_success_at
    assert updated.consecutive_failures == 3
    assert updated.consecutive_empty_results == 2
    assert updated.last_error == existing_source.last_error


def test_seed_creates_and_updates_inactive_reason(monkeypatch):
    organization_repository = FakeOrganizationRepository()

    organization_entries = [
        {
            "slug": "example",
            "name": "Example Organization",
            "website": "https://example.com",
        }
    ]

    source_entries = [
        {
            "organization": "example",
            "name": "Example News",
            "url": "https://example.com/feed.xml",
            "source_type": "news",
            "connector_type": "rss",
            "active": False,
            "inactive_reason": "Feed temporarily unavailable.",
        }
    ]

    monkeypatch.setattr(
        FakeSourceRepository,
        "existing_source",
        None,
    )
    monkeypatch.setattr(
        FakeSourceRepository,
        "updated_source",
        None,
    )
    monkeypatch.setattr(
        seed_module,
        "SessionLocal",
        lambda: FakeSession(),
    )
    monkeypatch.setattr(
        seed_module,
        "SqlAlchemyOrganizationRepository",
        lambda session: organization_repository,
    )
    monkeypatch.setattr(
        seed_module,
        "SqlAlchemySourceRepository",
        lambda session: FakeSourceRepository(),
    )
    monkeypatch.setattr(
        seed_module,
        "load_organizations",
        lambda: organization_entries,
    )
    monkeypatch.setattr(
        seed_module,
        "load_sources",
        lambda: source_entries,
    )

    seed_module.seed()

    created = FakeSourceRepository.existing_source

    assert created is not None
    assert created.active is False
    assert created.inactive_reason == "Feed temporarily unavailable."
    assert FakeSourceRepository.updated_source is None

    source_entries[0]["inactive_reason"] = (
        "Feed discontinued by publisher."
    )

    seed_module.seed()

    updated = FakeSourceRepository.updated_source

    assert updated is not None
    assert updated.id == created.id
    assert updated.active is False
    assert updated.inactive_reason == "Feed discontinued by publisher."