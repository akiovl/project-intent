# Taxonomy patterns

Choose domains from the project's actual reasons to change. Combine or rename these patterns; do not copy all of them.

Name domains in language a non-technical owner would naturally use. A vibe coder should be able to start with a desired outcome and locate the right behavior page without knowing framework, service, package, or directory names.

## Software product or service

- experiences and workflows
- capabilities and rules
- accounts, access, trust, and privacy
- integrations and delivery
- lifecycle, resilience, and operations

Do not default to `frontend` and `backend` unless those distinctions genuinely help readers locate complementary intent.

## Library, framework, or SDK

- public API and supported use cases
- behavior and invariants
- compatibility and versioning
- errors and diagnostics
- performance and resource guarantees
- packaging and distribution

Coverage entries may be modules, public entry points, protocols, command groups, or supported integration paths.

## CLI or developer tool

- command families and workflows
- inputs, outputs, exit behavior, and diagnostics
- configuration and precedence
- state, safety, and destructive operations
- automation and non-interactive use
- compatibility and distribution

## API, platform, or infrastructure

- consumers and entry points
- resources and lifecycle
- identity, permissions, isolation, and auditability
- consistency, delivery, retries, and failure behavior
- quotas and boundaries
- operator workflows and recovery

## Documentation or knowledge repository

- audiences and learning outcomes
- content families and coverage
- navigation and discovery
- editorial voice, terminology, and evidence standards
- publishing and versioning
- contribution, review, and maintenance

Coverage entries may be guides, references, tutorials, policies, curricula, or published collections—not individual pages when they form one continuous contract.

## Research or data project

- questions and intended decisions
- sources and provenance
- collection and inclusion rules
- transformations and methodology
- outputs, interpretation, and uncertainty
- reproducibility, ethics, access, and retention

## Content, media, or creative project

- audience and promise
- formats and channels
- editorial or creative principles
- production workflow and approval
- rights, attribution, safety, and accessibility
- publishing, correction, and archival behavior

## Operations or policy project

- stakeholders and responsibilities
- intake and decision workflows
- service levels and escalation
- controls, evidence, and audit
- exceptions and recovery
- reporting and continuous improvement

## Contract sizing

Keep one continuous stakeholder experience or coherent guarantee in one leaf. Split when parts have different reasons to change, owners of intent, triggers, failure models, or compatibility promises. Do not split merely because the implementation uses multiple files or services.

Size for progressive disclosure: the entrypoint gives the whole-project model, maps route the reader, and leaves answer one coherent behavior question. Avoid both giant encyclopedic pages and file-by-file fragments.
