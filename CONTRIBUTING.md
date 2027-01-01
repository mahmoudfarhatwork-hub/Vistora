# Contributing

## Current stage

The repository is in bootstrap/specification. Do not represent planned modules as implemented. Keep changes small, reviewable, and supported by tests or a written validation plan.

## Commit convention

Use Conventional Commits:
- feat: user-visible capability
- fix: defect correction
- docs: documentation
- test: tests or validation
- refactor: behavior-preserving restructuring
- perf: performance improvement
- build: build or dependency change
- ci: automation
- chore: maintenance

Examples: feat: add non-destructive layer stack; fix: preserve project recovery data.

## Pull requests

Describe the problem, behavior changed, validation performed, known limitations, and licensing implications. Do not commit credentials, model weights, user media, or generated binaries unless explicitly approved.

## Releases

Release Please creates or updates release PRs from Conventional Commits on the default branch. Do not edit generated release versions or changelog sections by hand unless the release automation is intentionally being replaced.

PROJECT_STATUS.md is generated from GitHub metadata and events. Do not edit it manually.
