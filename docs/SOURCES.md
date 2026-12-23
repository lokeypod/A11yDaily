# A11yDaily Source Registry

**Version:** 2.0  
**Status:** Living Document  
**Last Updated:** December 2026

---

## 1. Purpose

The Source Registry is the foundation of A11yDaily's accessibility intelligence engine.

It defines where A11yDaily discovers information, how sources are evaluated, how content is retrieved, and how source reliability is maintained.

Our objective is not to collect the greatest possible volume of accessibility content. Our objective is to discover the most relevant, trustworthy, and useful information for digital accessibility professionals.

All source selection and ingestion decisions must align with the A11yDaily Vision and Constitution.

## 2. Editorial Principles

### Trust over volume

A smaller collection of reliable, authoritative sources is more valuable than a large collection of unverified sources.

### Intelligence over aggregation

Sources should contribute information that helps accessibility professionals understand developments, assess their significance, and make informed decisions.

### Original sources first

Whenever possible, prioritize original publications over secondary reporting, commentary, or republished content.

### Diverse perspectives

Include information from standards organizations, government agencies, researchers, technology companies, accessibility practitioners, advocates, and people with disabilities.

Institutional authority is valuable, but it is not the only measure of expertise.

### Transparency

Preserve original source attribution, publication dates when known, and discovery dates.

Unknown information must remain unknown rather than being inferred or fabricated.

### Global perspective

A11yDaily serves the global digital accessibility community. Source selection should progressively expand beyond individual countries, jurisdictions, industries, and professional disciplines.

## 3. Content Coverage

A11yDaily covers the digital accessibility ecosystem.

Core coverage areas include:

- Web accessibility
- Mobile and application accessibility
- Document accessibility
- Accessibility standards and specifications
- Legal and regulatory developments
- Assistive technology
- Inclusive design and user experience
- Accessibility testing and remediation
- Accessibility engineering
- Procurement and conformance reporting
- Accessibility research
- Artificial intelligence and accessibility
- Education and professional development
- Community perspectives and lived experience
- Accessibility tools and software
- Conferences and industry events

### Document Accessibility

Document accessibility is a first-class editorial pillar, as established in Article VI of the Constitution.

Coverage includes:

- PDF and PDF/UA
- Microsoft Word
- Microsoft Excel
- Microsoft PowerPoint
- EPUB
- Google Workspace
- OCR
- Tagged PDFs
- Accessible forms
- Document remediation
- Accessible publishing workflows
- Document testing and validation
- Procurement requirements

Document accessibility must receive meaningful and sustained coverage alongside web, mobile, legal, and standards content.

## 4. Registry Architecture

The Source Registry separates editorial governance, source configuration, operational state, and ingestion implementation.

### Editorial governance

`docs/SOURCES.md`

Defines source selection principles, evaluation criteria, lifecycle policies, and onboarding procedures.

### Organization configuration

`apps/api/app/config/organizations.yaml`

Defines the organizations responsible for publishing or maintaining accessibility information.

### Source configuration

`apps/api/app/config/sources.yaml`

Defines individual ingestion endpoints and their configuration.

### Registry loading

`apps/api/app/config/registry_loader.py`

Loads organization and source configuration from YAML.

### Domain object creation

`apps/api/app/config/registry_factory.py`

Transforms registry configuration into domain objects.

### Registry synchronization

`apps/api/app/database/seed.py`

Synchronizes registry configuration with persisted database records.

### Operational persistence

PostgreSQL maintains persisted organizations, sources, activation status, and ingestion telemetry.

Registry configuration is authoritative for configured source attributes. The ingestion service is authoritative for observed operational health and ingestion telemetry.

Registry synchronization must preserve existing operational history.

### Ingestion

Connector implementations retrieve information from active sources.

The ingestion pipeline must remain independent of individual publishers and delivery channels wherever practical.

## 5. Organization Profiles

An organization represents a publisher, institution, company, community, or other entity responsible for maintaining one or more information sources.

Organization configuration includes:

| Attribute | Purpose |
|---|---|
| slug | Stable configuration identifier |
| name | Organization name |
| website | Official website |
| description | Organization purpose and relevance |
| authority_score | Editorial assessment of authority |
| verified | Whether the organization has been verified |

An organization may maintain multiple sources.

Organization authority does not automatically establish the accuracy of every publication associated with that organization.

## 6. Source Profiles

A source represents an individual endpoint from which A11yDaily discovers information.

### Configured attributes

| Attribute | Purpose |
|---|---|
| organization | Associated organization slug |
| name | Human-readable source name |
| url | Ingestion endpoint |
| source_type | Primary source classification |
| connector_type | Retrieval method |
| authority_score | Source-level editorial authority |
| active | Whether ingestion is enabled |
| refresh_minutes | Intended refresh interval |
| description | Optional source description |
| health_status | Initial health status for new sources |
| inactive_reason | Optional explanation for deactivation |
| scraper_item_selector | HTML item selection |
| scraper_title_selector | HTML title selection |
| scraper_link_selector | HTML link selection |

Scraper selectors are required for active sources using the current HTML listing adapter.

### Operational attributes

The application maintains the following operational information:

| Attribute | Purpose |
|---|---|
| id | Persistent source identifier |
| health_status | Current recorded source health |
| last_attempt_at | Most recent ingestion attempt |
| last_success_at | Most recent successful ingestion |
| consecutive_failures | Number of consecutive failed attempts |
| consecutive_empty_results | Number of consecutive empty retrievals |
| last_error | Most recent recorded ingestion error |

Operational telemetry must not be reset during routine registry synchronization.

## 7. Source Types

Source types classify the primary nature of a source.

| Type | Description |
|---|---|
| standards | Standards and technical specifications |
| government | Government information and guidance |
| legal | Legislation, regulations, and legal developments |
| blog | Editorial and practitioner articles |
| news | News and announcements |
| community | Community discussions and shared knowledge |
| video | Video-based educational or informational content |
| open_source | Open-source projects and releases |
| document_accessibility | Document accessibility resources and developments |
| research | Academic and professional research |
| vendor | Commercial accessibility and technology providers |

Source types are not intended to replace detailed topic classification.

A source may publish information relevant to multiple accessibility topics.

## 8. Connector Types

Connector types define how information is retrieved.

| Connector | Description | Implementation status |
|---|---|---|
| rss | RSS or compatible feed retrieval | Implemented |
| scraper | Configured HTML listing retrieval | Implemented |
| api | Structured API retrieval | Defined; implementation pending |
| manual | Manually curated information | Defined; implementation pending |

Prefer structured, publisher-supported retrieval methods when available.

New connector implementations should be introduced only when existing methods cannot reasonably satisfy a source requirement.

## 9. Source Evaluation

Candidate sources should be evaluated before being added to the active registry.

Evaluation criteria include:

- Relevance to digital accessibility
- Subject matter expertise
- Originality of information
- Editorial credibility
- Transparency and attribution
- Publication consistency
- Content quality
- Retrieval reliability
- Publisher permissions and restrictions
- Contribution to balanced content coverage

Sources should provide meaningful professional value rather than merely increase the volume of available content.

### Authority scoring

Authority scores represent an editorial assessment of the reliability and subject matter authority of an organization or source.

Proposed scoring guidance:

| Score | Interpretation |
|---|---|
| 95–100 | Primary authoritative institutions or highly authoritative specialist resources |
| 85–94 | Established professional organizations, recognized experts, or reputable industry publishers |
| 70–84 | Credible specialist publications and experienced practitioners |
| 50–69 | Emerging sources or sources requiring additional contextual verification |
| 0–49 | Limited established authority or insufficient verification |

Authority scores are not guarantees of factual accuracy.

They must not be confused with AI confidence, source health, popularity, or content relevance.

Organization-level and source-level authority may differ.

Scores should be reviewed as additional information becomes available.

## 10. Source Lifecycle

Sources have two distinct lifecycle dimensions: administrative activation and operational health.

### Administrative activation

- Active: Eligible for ingestion.
- Inactive: Excluded from ingestion.

An inactive source may remain in the registry for historical reference, future evaluation, or eventual reactivation.

### Operational health

| Status | Meaning |
|---|---|
| healthy | Source is recorded as operating normally |
| degraded | Source has encountered reliability or retrieval problems |
| inactive | Recorded inactive health classification |

Administrative activation and operational health are independent.

A source may be administratively inactive while retaining its previous operational health status.

### Deactivation

Sources may be deactivated for reasons including:

- Discontinued publication
- Unavailable ingestion endpoint
- Publisher retrieval restrictions
- Persistent retrieval failures
- Insufficient content relevance
- Editorial quality concerns
- Replacement by a more appropriate source

When a reason is known, it should be recorded in `inactive_reason`.

Existing ingestion history must be preserved.

Sources removed from the registry are deactivated rather than automatically deleted from the database.

### Reactivation

Before reactivating a source:

1. Confirm that the source remains relevant.
2. Validate its ingestion endpoint.
3. Confirm connector configuration.
4. Review publisher restrictions.
5. Enable the source in the registry.
6. Synchronize the registry.
7. Validate ingestion.

Reactivation clears the inactive reason while preserving existing operational history.

Subsequent ingestion establishes updated operational health.

## 11. Source Onboarding

Every new source should follow a consistent onboarding process.

### Step 1 — Identify

Identify a publisher or resource relevant to digital accessibility.

### Step 2 — Evaluate

Assess authority, relevance, originality, and contribution to content coverage.

### Step 3 — Discover

Identify a suitable ingestion endpoint.

Prefer RSS feeds and supported APIs over HTML scraping where practical.

### Step 4 — Validate

Confirm that the endpoint:

- Is reachable.
- Returns the expected content.
- Provides relevant information.
- Supports reliable extraction of titles and URLs.
- Provides publication dates when available.
- Can be retrieved responsibly.

### Step 5 — Register

Add the organization if it does not already exist.

Add the source to the source registry with appropriate classification, authority, activation status, and connector configuration.

### Step 6 — Test

Run lint checks and automated tests.

Synchronize the registry with the database.

Run the ingestion pipeline.

### Step 7 — Verify

Review:

- Source registration
- Retrieved content
- Original publication URLs
- Publication and discovery dates
- Duplicate detection
- Source health
- Operational telemetry
- Content relevance

### Step 8 — Document and commit

Document significant decisions or limitations.

Commit and push validated changes to the repository.

## 12. Responsible Ingestion

A11yDaily respects the work and rights of original publishers.

Ingestion should:

- Prefer publicly available, publisher-supported endpoints.
- Respect applicable licensing and usage restrictions.
- Review relevant terms of service and automated retrieval policies.
- Avoid excessive requests.
- Preserve attribution and original publication links.
- Avoid unnecessary reproduction of original content.
- Avoid circumventing authentication, paywalls, or anti-bot protections.

When responsible automated retrieval is unavailable, retain the source as inactive when appropriate and document the reason.

Publisher accessibility and ingestion accessibility are separate considerations. A retrieval restriction does not imply that the publisher's content is inaccessible to people with disabilities.

## 13. Source Discovery Catalog

The following organizations and communities represent candidates for ongoing source discovery.

Inclusion in this catalog does not imply that an ingestion endpoint has been validated or activated.

### Standards and specifications

- World Wide Web Consortium (W3C)
- Web Accessibility Initiative (WAI)
- WCAG Working Group
- ARIA Working Group
- International Organization for Standardization (ISO)
- European Telecommunications Standards Institute (ETSI)

### Government and regulatory

- U.S. Department of Justice
- U.S. Access Board
- Section508.gov
- Federal Register
- GOV.UK accessibility resources
- European Union accessibility resources

### Document accessibility

- PDF Association
- PDF Accessibility Checker (PAC)
- Adobe Accessibility
- Microsoft Accessibility
- Google Accessibility
- DAISY Consortium

### Professional organizations

- International Association of Accessibility Professionals (IAAP)
- Knowbility

### Industry and practitioner expertise

- WebAIM
- Deque Systems
- TPGi
- Level Access
- AbilityNet
- The A11Y Project
- Accessibility Developer Guide
- Accessible Social

### Research

- Universities and academic institutions
- Accessibility research organizations
- Relevant research publications

### Community and open source

- Independent accessibility practitioners
- Disability advocates
- Accessibility-related GitHub projects and releases
- Relevant Reddit communities
- Accessibility-focused YouTube channels
- Community-maintained educational resources

## 14. Registry Maintenance

The registry is a living component of A11yDaily.

Periodic review should consider:

- Source availability
- Source health
- Changes to ingestion endpoints
- Changes in publisher policies
- Content relevance
- Authority assessments
- Duplicate or redundant coverage
- Underrepresented accessibility topics
- Geographic and professional diversity

Inactive sources should be periodically evaluated for possible recovery.

Source expansion should prioritize meaningful improvements to coverage rather than arbitrary growth targets.

## 15. Future Capabilities

As A11yDaily evolves, the registry may support:

- Detailed topic associations
- Source discovery automation
- Source-level ingestion scheduling
- Automated recovery evaluation
- Editorial review workflows
- Source quality analytics
- Publisher attribution enhancements
- Additional connector implementations
- Geographic and jurisdictional classification

These capabilities are future considerations and do not imply current implementation.

## Related Documents

- VISION.md
- CONSTITUTION.md
- ARCHITECTURE.md
- PRD.md
- project-management/ROADMAP.md