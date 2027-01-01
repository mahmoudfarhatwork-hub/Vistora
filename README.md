# Vistora

**A local-first creative suite for Windows.**

Vistora is planned as one integrated desktop workspace for image editing, graphic design, video editing, audio production, and locally executed AI tools.

## Product commitments

- Windows desktop first.
- Local-only operation: user projects, media, models, and processing remain on the user's device.
- No mandatory account, cloud storage, cloud rendering, telemetry, or remote AI service.
- AI features must run through locally installed models and local inference runtimes.
- Non-destructive editing and recoverable project data are core requirements.
- Freemium is acceptable only when both free and paid tiers remain usable without cloud dependency or recurring online checks.

## Modules

1. Raster image editing and photo workflow.
2. Vector design, layout, and reusable design assets.
3. Multitrack video editing, effects, titles, and export.
4. Audio recording, editing, mixing, and mastering tools.
5. Local AI workspace for image, video, audio, and assistant-style utilities where hardware and licenses permit.
6. Shared project library, media browser, render queue, and settings.

See [docs/PROJECT_STUDY.md](docs/PROJECT_STUDY.md) for the researched product, market, technical, licensing, and feasibility study.

## Repository status

This repository is at the **bootstrap/specification stage**. The initial commit establishes product scope, architecture decisions, development rules, and automated project-status tracking. It does not claim that an editor, renderer, or AI model runtime has already been implemented.

See PROJECT_STATUS.md for automatically refreshed repository activity and release information, docs/PROJECT_SCOPE.md for requirements, and docs/ROADMAP.md for staged delivery.

## Versioning

The `version.txt` file records the current development version. When a Git tag or GitHub Release is published, `PROJECT_STATUS.md` automatically detects it and displays the released version, release date, and repository activity. It also refreshes after pushes, pull requests, issues, comments, and completed validation workflows.

Use version tags for actual application releases (for example, `v1.0.0`). Do not create a release tag for a documentation-only change.

## Development principles

- Prove technology choices with small benchmarks before committing to a large framework.
- Keep media operations deterministic and testable.
- Treat codecs, fonts, plugins, and AI model weights as separately licensed dependencies.
- Never silently upload user content.
- Prefer explicit capability checks and clear hardware requirements over promising every feature on every PC.
