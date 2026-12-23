from uuid import uuid4

from app.domain.source import ConnectorType, Source, SourceType
from app.persistence.mappers.source_mapper import SourceMapper


def create_source() -> Source:
    return Source(
        id=uuid4(),
        organization_id=uuid4(),
        name="W3C Accessibility News",
        url="https://www.w3.org/WAI/news/",
        source_type=SourceType.STANDARDS,
        connector_type=ConnectorType.RSS,
        authority_score=100,
        active=True,
        refresh_minutes=60,
        description="Accessibility standards and guidance from W3C.",
    )


def test_mapper_converts_domain_source_to_model() -> None:
    source = create_source()

    model = SourceMapper.to_model(source)

    assert model.id == source.id
    assert model.organization_id == source.organization_id
    assert model.name == source.name
    assert model.url == source.url
    assert model.source_type == source.source_type
    assert model.connector_type == source.connector_type
    assert model.authority_score == source.authority_score
    assert model.active == source.active
    assert model.refresh_minutes == source.refresh_minutes
    assert model.description == source.description


def test_mapper_converts_model_back_to_domain() -> None:
    source = create_source()
    model = SourceMapper.to_model(source)

    result = SourceMapper.to_domain(model)

    assert result == source

def test_mapper_converts_scraper_connector_type_to_enum() -> None:
    source = create_source()
    model = SourceMapper.to_model(source)

    model.connector_type = "scraper"

    restored_source = SourceMapper.to_domain(model)

    assert restored_source.connector_type is ConnectorType.SCRAPER


def test_mapper_preserves_inactive_reason_in_model() -> None:
    source = create_source()
    source.active = False
    source.inactive_reason = "Automated retrieval blocked."

    model = SourceMapper.to_model(source)

    assert model.active is False
    assert model.inactive_reason == source.inactive_reason


def test_mapper_restores_inactive_reason_to_domain() -> None:
    source = create_source()
    source.active = False
    source.inactive_reason = "Automated retrieval blocked."

    model = SourceMapper.to_model(source)
    restored_source = SourceMapper.to_domain(model)

    assert restored_source.active is False
    assert restored_source.inactive_reason == source.inactive_reason
    assert restored_source == source


def test_mapper_preserves_default_inactive_reason() -> None:
    source = create_source()

    model = SourceMapper.to_model(source)
    restored_source = SourceMapper.to_domain(model)

    assert source.inactive_reason is None
    assert model.inactive_reason is None
    assert restored_source.inactive_reason is None