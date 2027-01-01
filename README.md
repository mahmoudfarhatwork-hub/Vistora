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

## Repository status

This repository is at the **bootstrap/specification stage**. The initial commit establishes product scope, architecture decisions, development rules, and automated project-status tracking. It does not claim that an editor, renderer, or AI model runtime has already been implemented.

See PROJECT_STATUS.md for automatically refreshed repository activity and release information, docs/PROJECT_SCOPE.md for requirements, and docs/ROADMAP.md for staged delivery.

## Versioning

The current development version is stored in `version.txt`. Release Please monitors Conventional Commits on `main` and proposes the next version plus changelog in a release pull request. After that release PR is merged, GitHub tags/releases and `PROJECT_STATUS.md` are refreshed automatically.

**One-time GitHub setting:** open **Settings → Actions → General → Workflow permissions** and enable **Allow GitHub Actions to create and approve pull requests**. Without this repository setting, Release Please can prepare its release branch and changes but GitHub blocks it from opening the release pull request.


Releases and changelog updates are automated with Release Please. Use Conventional Commits on the main branch (for example, feat: add media browser, fix: preserve project recovery data). The generated status file follows tags, releases, pull requests, and CI events.

## Development principles

- Prove technology choices with small benchmarks before committing to a large framework.
- Keep media operations deterministic and testable.
- Treat codecs, fonts, plugins, and AI model weights as separately licensed dependencies.
- Never silently upload user content.
- Prefer explicit capability checks and clear hardware requirements over promising every feature on every PC.
